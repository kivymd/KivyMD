/*
 * ============================================================================
 * Ripple Sparkle Fragment Shader (iOS-Style Expanding Wave & Sparkles)
 * ============================================================================
 *
 * Description:
 *   Renders an interactive ripple effect with animated sparkling particles
 *   confined to a rounded rectangle widget. The effect is driven by a progress
 *   value and produces the following visual layers:
 *     1. Signed Distance Field (SDF) rounded rectangle clipping with anti-aliasing.
 *     2. Expanding soft ring (wavefront) used as a sparkle emission mask.
 *     3. Expanding soft circle (filled wave) tinted by the base ripple color.
 *     4. Procedural sparkle field generated from triangular noise with
 *        time-driven threshold bands for twinkling.
 *     5. Turbulence density map built from three rotating circle grids,
 *        modulating sparkle intensity to create a swirling burst look.
 *
 * Uniforms:
 *   - vec2 in_widgetPos       : Widget bottom-left position in screen coordinates.
 *   - vec2 in_widgetSize      : Widget dimensions (width, height).
 *   - vec2 in_touch           : Ripple origin in screen coordinates.
 *   - float in_progress       : Normalized animation progress (0.0 to 1.0).
 *   - float in_maxRadius      : Maximum ripple radius in pixels.
 *   - float in_noisePhase     : Time phase used for sparkle twinkling.
 *   - float in_turbulencePhase: Time phase used for turbulence animation.
 *   - vec4 in_color           : Base wave color and opacity (RGBA).
 *   - vec4 in_sparkleColor    : Sparkle color and intensity (RGBA).
 *   - vec4 in_radius         : Corner radius of the rounded rectangle in pixels.
 * ============================================================================
 */

#ifdef GL_ES
precision highp float;
#endif

varying vec2 v_pos;

uniform vec2 in_widgetPos;
uniform vec2 in_widgetSize;
uniform vec2 in_touch;

uniform float in_progress;
uniform float in_maxRadius;
uniform float in_noisePhase;
uniform float in_turbulencePhase;

uniform vec4 in_color;
uniform vec4 in_sparkleColor;
uniform vec4 in_radius;

const vec2 tCircle1 = vec2(0.3, 0.6);
const vec2 tCircle2 = vec2(0.7, 0.4);
const vec2 tCircle3 = vec2(0.5, 0.5);

const vec2 tRotation1 = vec2(0.1, 0.2);
const vec2 tRotation2 = vec2(0.3, 0.4);
const vec2 tRotation3 = vec2(0.5, 0.6);

const float PI = 3.14159265359;
const float EPSILON = 0.0001;


// ============================================================================
// Saturate
// ============================================================================

float saturate(float v) {
    return clamp(v, 0.0, 1.0);
}


// ============================================================================
// Triangular noise
// ============================================================================

float triangleNoise(vec2 n) {
    n = fract(
        n
        * vec2(
            5.3987,
            5.4421
        )
    );

    n += dot(
        n.yx,
        n.xy + vec2(21.5351, 14.3137)
    );

    float xy = n.x * n.y;

    return
        fract(xy * 95.4307)
        + fract(xy * 75.04961)
        - 1.0;
}


// ============================================================================
// Threshold
// ============================================================================

float threshold(
    float v,
    float low,
    float high
) {
    return
        step(low, v)
        * (1.0 - step(high, v));
}


// ============================================================================
// Sparkles
// ============================================================================

float sparkles(
    vec2 uv,
    float t
) {
    float n = triangleNoise(uv);

    float s = 0.0;

    for (int i = 0; i < 4; ++i) {
        float fi = float(i);

        float low = fi * 0.1;
        float high = low + 0.05;

        float offset =
            sin(
                PI
                * (t + 0.35 * fi)
            );

        s += threshold(
            n + offset,
            low,
            high
        );
    }

    return saturate(s);
}


// ============================================================================
// Soft circle
// ============================================================================

float softCircle(
    vec2 uv,
    vec2 xy,
    float radius,
    float blur
) {
    float blurHalf = blur * 0.5;

    float d = distance(uv, xy);

    return
        1.0
        - smoothstep(
            1.0 - blurHalf,
            1.0 + blurHalf,
            d / max(radius, EPSILON)
        );
}


// ============================================================================
// Soft ring
// ============================================================================

float softRing(
    vec2 uv,
    vec2 xy,
    float radius,
    float progress,
    float blur
) {
    float thickness = 0.05 * radius;
    float currentRadius = radius * progress;

    float outerCircle = softCircle(
        uv,
        xy,
        currentRadius + thickness,
        blur
    );

    float innerCircle = softCircle(
        uv,
        xy,
        max(currentRadius - thickness, 0.0),
        blur
    );

    return saturate(outerCircle - innerCircle);
}


// ============================================================================
// 2D rotation matrix
// ============================================================================

mat2 rotate2d(vec2 rad) {
    return mat2(
        rad.x,
        -rad.y,
        rad.y,
        rad.x
    );
}


// ============================================================================
// Circle grid cell
// ============================================================================

float circle_grid(
    vec2 resolution,
    vec2 coord,
    vec2 center,
    vec2 rotation,
    float cellDiameter
) {
    coord =
        rotate2d(rotation)
        * (center - coord)
        + center;

    coord =
        mod(coord, cellDiameter)
        / resolution;

    float normalRadius =
        cellDiameter
        / resolution.y
        * 0.5;

    float radius = 0.65 * normalRadius;

    return softCircle(
        coord,
        vec2(normalRadius),
        radius,
        radius * 50.0
    );
}


// ============================================================================
// Turbulence
// ============================================================================

float turbulence(
    vec2 uv,
    float tPhase
) {
    const vec2 scale = vec2(0.8);

    uv = uv * scale;

    float g1 = circle_grid(
        scale,
        uv,
        tCircle1,
        tRotation1,
        0.17
    );

    float g2 = circle_grid(
        scale,
        uv,
        tCircle2,
        tRotation2,
        0.2
    );

    float g3 = circle_grid(
        scale,
        uv,
        tCircle3,
        tRotation3,
        0.275
    );

    float v = (g1 * g1 + g2 - g3) * 0.5;

    return saturate(0.45 + 0.8 * v);
}


// ============================================================================
// Rounded rectangle SDF
// ============================================================================

float sdRoundRect(
    vec2 p,
    vec2 b,
    vec4 r
) {
    // r: vec4(top-left, top-right, bottom-right, bottom-left)
    float corner_r =
        (p.x < 0.0) ?
            ((p.y > 0.0) ? r.x : r.w) :
            ((p.y > 0.0) ? r.y : r.z);

    vec2 q = abs(p) - b + vec2(corner_r);

    return
        length(max(q, 0.0))
        + min(max(q.x, q.y), 0.0)
        - corner_r;
}


// ============================================================================
// Sub progress
// ============================================================================

float subProgress(
    float start,
    float end,
    float progress
) {
    float sub = clamp(
        progress,
        start,
        end
    );

    return (sub - start) / (end - start);
}


// ============================================================================
// Fragment shader
// ============================================================================

void main(void) {
    float prog = saturate(in_progress);

    if (prog <= 0.001) {
        gl_FragColor = vec4(0.0);
        return;
    }

    // ------------------------------------------------------------------------
    // Local coordinates
    // ------------------------------------------------------------------------

    vec2 localP = v_pos - in_widgetPos;

    vec2 halfSize = in_widgetSize * 0.5;
    vec2 localCenterP = localP - halfSize;

    // ------------------------------------------------------------------------
    // Rounded rectangle clipping
    // ------------------------------------------------------------------------

    float distToBorder = sdRoundRect(
        localCenterP,
        halfSize,
        in_radius
    );

    if (distToBorder > 0.0) {
        gl_FragColor = vec4(0.0);
        return;
    }

    // ------------------------------------------------------------------------
    // Ripple center
    // ------------------------------------------------------------------------

    vec2 center = in_touch - in_widgetPos;

    // ------------------------------------------------------------------------
    // Noise coordinate normalization
    //
    // The reference shader uses a 0..1 coordinate range.
    // Local pixel coordinates are normalized by widget height to preserve
    // the sparkle scale regardless of widget size.
    // ------------------------------------------------------------------------

    vec2 uvForNoise =
        localP
        / in_widgetSize.y;

    vec2 uvCenter =
        center
        / in_widgetSize.y;

    // ------------------------------------------------------------------------
    // Timing
    // ------------------------------------------------------------------------

    float fadeIn = subProgress(
        0.0,
        0.13,
        prog
    );

    float scaleIn = subProgress(
        0.0,
        1.0,
        prog
    );

    float fadeOutNoise = subProgress(
        0.4,
        0.5,
        prog
    );

    float fadeOutRipple = subProgress(
        0.4,
        1.0,
        prog
    );

    // ------------------------------------------------------------------------
    // Radius and ring
    // ------------------------------------------------------------------------

    float currentRadius =
        in_maxRadius
        * scaleIn;

    float normRadius =
        currentRadius
        / in_widgetSize.y;

    float ring = softRing(
        uvForNoise,
        uvCenter,
        normRadius,
        1.0,
        1.0
    );

    float alpha =
        min(
            fadeIn,
            1.0 - fadeOutNoise
        );

    // ------------------------------------------------------------------------
    // Density and turbulence
    // ------------------------------------------------------------------------

    vec2 densityUV =
        uvForNoise
        - mod(
            uvForNoise,
            vec2(0.05)
        );

    float turb = turbulence(
        uvForNoise,
        in_turbulencePhase
    );

    // ------------------------------------------------------------------------
    // Sparkles
    // ------------------------------------------------------------------------

    float sparkleAlpha =
        sparkles(
            densityUV,
            in_noisePhase
        )
        * ring
        * alpha
        * turb;

    // ------------------------------------------------------------------------
    // Wave
    // ------------------------------------------------------------------------

    float fade =
        min(
            fadeIn,
            1.0 - fadeOutRipple
        );

    float waveAlpha =
        softCircle(
            uvForNoise,
            uvCenter,
            normRadius,
            1.0
        )
        * fade
        * in_color.a;

    // ------------------------------------------------------------------------
    // Color mixing
    // ------------------------------------------------------------------------

    vec4 waveColor = vec4(
        in_color.rgb * waveAlpha,
        waveAlpha
    );

    vec4 sparkleColor = vec4(
        in_sparkleColor.rgb * in_sparkleColor.a,
        in_sparkleColor.a
    );

    vec4 rippleEffect = mix(
        waveColor,
        sparkleColor,
        sparkleAlpha
    );

    gl_FragColor = rippleEffect;
}
