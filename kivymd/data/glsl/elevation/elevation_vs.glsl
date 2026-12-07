varying vec2 v_pos;

void main(void) {
    v_pos = vPosition.xy;
    tex_coord0 = vTexCoords0;
    frag_color = vec4(1.0);
    gl_Position =
        projection_mat
        * modelview_mat
        * vec4(
            vPosition.xy,
            0.0,
            1.0
        );
}
