/* TODO: COMPLETE THE PARALLEL MANDELBROT FUNCTION HERE */
int mandlebrot_par(double r_min, double r_max, double i_min, double i_max, int width, int height){
    double r_step = (r_max - r_min) / width;
    double i_step = (i_max - i_min) / height;
    double eps  = 1.0e-5;
    struct c_complex c;
    int in_count = 0; 
    #pragma omp parallel for reduction(+:in_count) collapse(2)
    // Collapse the two loops to parallelize over both dimensions
    // This allows OpenMP to distribute the iterations across threads more efficiently
    
    for (int i = 0; i < width; ++i) {
        double real = r_min + i * r_step + eps ;
        for (int j = 0; j < height; ++j) {
            double imag = i_min + j * i_step + eps;
            c.r = real;
            c.i = imag;
            if (test_point(c, MAX_ITER)) {
                in_count++;
            }
        }
    }    
    return in_count;    
}
