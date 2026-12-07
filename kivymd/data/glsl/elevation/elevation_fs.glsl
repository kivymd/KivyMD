/*
- ============================================================================
- Elevation Fragment Shader (Analytical 2D Box Shadow)
- ============================================================================
 *
- Description:
-   Renders a soft, analytical 2D Gaussian box shadow for a widget using
-   error-function integration along horizontal and vertical axes to avoid
-   sharp corner artifacts under offset and blur.
 *
- Uniforms:
-   - vec2 in_rect_size   : Shadow quad size in pixels.
-   - vec2 in_widget_size : Widget dimensions (width, height) in pixels.
-   - vec2 in_offset      : Shadow offset vector (x, y) in pixels.
-   - float in_blur       : Base blur radius in pixels.
-   - float in_spread     : Shadow spread adjustment in pixels.
-   - vec4 in_radius      : Corner radii (top-left, top-right, bottom-right, bottom-left).
-   - vec4 in_color       : Shadow base color and opacity (RGBA).
- ============================================================================
 */


#ifdef GL_ES
precision highp float;
#endif

varying vec2 v_pos;

uniform vec2 in_rect_size;
uniform vec2 in_widget_size;
uniform vec2 in_offset;
uniform float in_blur;
uniform float in_spread;
uniform vec4 in_radius;
uniform vec4 in_color;

const float SQRT2 = 1.41421356;
const float INV_SQRT2 = 0.70710678;
const float EPSILON = 0.0001;


// ============================================================================
// Error function approximation
// ============================================================================

float erfApprox(float x) {
    float s = sign(x);
    float a = abs(x);

    float t = 1.0 / (1.0 + 0.3275911 * a);

    float y =
        1.0
        - (
            (
                (
                    (1.061405429 * t - 1.453152027) * t
                    + 1.421413741
                ) * t
                - 0.284496736
            ) * t
            + 0.254829592
        ) * t * exp(-a * a);

    return s * y;
}


// ============================================================================
// Normalize corner radii
// ============================================================================

vec4 normalizeRadii(vec4 radii, vec2 halfSize) {
    radii = max(radii, vec4(0.0));

    float width = halfSize.x * 2.0;
    float height = halfSize.y * 2.0;

    float scale = 1.0;

    // Top edge: TL + TR
    scale = min(
        scale,
        width / max(radii.x + radii.y, EPSILON)
    );

    // Bottom edge: BL + BR
    scale = min(
        scale,
        width / max(radii.w + radii.z, EPSILON)
    );

    // Left edge: TL + BL
    scale = min(
        scale,
        height / max(radii.x + radii.w, EPSILON)
    );

    // Right edge: TR + BR
    scale = min(
        scale,
        height / max(radii.y + radii.z, EPSILON)
    );

    radii *= min(scale, 1.0);

    // Individual radius cannot exceed the smaller half-dimension.
    radii = min(
        radii,
        vec4(min(halfSize.x, halfSize.y))
    );

    return radii;
}


// ============================================================================
// Rounded rectangle signed distance field
// ============================================================================

float roundedBoxSDF(
    vec2 p,
    vec2 halfSize,
    vec4 radii
) {
    // Select radius according to the current corner.
    float radius;

    if (p.y >= 0.0) {
        radius = p.x < 0.0
            ? radii.x   // Top-left
            : radii.y;  // Top-right
    } else {
        radius = p.x >= 0.0
            ? radii.z   // Bottom-right
            : radii.w;  // Bottom-left
    }

    // Standard rounded-box SDF.
    vec2 q = abs(p) - halfSize + vec2(radius);

    float outside = length(max(q, vec2(0.0)));
    float inside = min(max(q.x, q.y), 0.0);

    return outside + inside - radius;
}


// ============================================================================
// Gaussian shadow falloff
// ============================================================================

// A pseudorandom angle [0..2*PI] based on the pixel coordinates v_pos.
float hashAngle(vec2 co) {
    float h = fract(sin(dot(co, vec2(12.9898, 78.233))) * 43758.5453);
    return h * 6.2831853;
}

float gaussianShadow(vec2 p, vec2 halfSize, vec4 radii, float sigma) {
    sigma = max(sigma, EPSILON);

    const int N = 17;
    const float half_extent = 2.0;

    // Shift the grid by one pixel to eliminate stair‑stepping pixelation.
    float angle = hashAngle(v_pos);
    float cs = cos(angle);
    float sn = sin(angle);
    mat2 rot = mat2(cs, -sn, sn, cs);
    vec2 cellJitter = (
        vec2(fract(sin(dot(v_pos, vec2(41.1, 289.7))) * 43758.5453),
        fract(sin(dot(v_pos, vec2(93.9, 173.3))) * 43758.5453)) - 0.5)
        * (2.0 / float(N)
    );

    float acc = 0.0;
    float wsum = 0.0;

    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            vec2 u = (vec2(float(i), float(j)) + 0.5) / float(N) * 2.0 - 1.0 + cellJitter;
            u = rot * u;
            vec2 offset = u * half_extent * sigma;

            float sdf = roundedBoxSDF(p + offset, halfSize, radii);
            float inShape = 1.0 - smoothstep(-0.5, 0.5, sdf);

            float w = exp(-0.5 * dot(u, u) * half_extent * half_extent);
            acc += inShape * w;
            wsum += w;
        }
    }

    return clamp(acc / max(wsum, EPSILON), 0.0, 1.0);
}

// ============================================================================
// Fragment shader
// ============================================================================

void main(void) {
    if (in_color.a <= EPSILON) {
        gl_FragColor = vec4(0.0);
        return;
    }

    vec2 centered = v_pos - in_rect_size * 0.5;
    vec2 p = centered - in_offset;

    vec2 halfSize = max(in_widget_size * 0.5, vec2(0.5));
    vec4 radii = normalizeRadii(in_radius, halfSize);

    float blur = max(in_blur, 1.0);
    float softness = max(in_spread, 0.0);
    float baseSigma = max(blur * 0.45, 0.5);
    float sigma = sqrt(baseSigma * baseSigma + softness * softness * 0.65);

    float shadow = gaussianShadow(p, halfSize, radii, sigma);
    float alpha = shadow * in_color.a;

    gl_FragColor = vec4(in_color.rgb * alpha, alpha);
}
