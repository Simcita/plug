/* 
 * DO NOT MODIFY THE CODE IN THIS FILE 
 */
int test_point(struct c_complex c, int max_iter) {
    double temp;
    struct c_complex z = c;
    for (int iter = 0; iter < max_iter; iter++){
        temp = (z.r*z.r)-(z.i*z.i)+c.r;
        z.i = z.r*z.i*2+c.i;
        z.r = temp;
        if ((z.r*z.r+z.i*z.i)>4.0) {
            return 0; // Outside
        }
    }
    return 1; // Inside
}

int mandlebrot_seq(double r_min, double r_max, double i_min, double i_max, int width, int height){    
    double r_step = (r_max - r_min) / width;
    double i_step = (i_max - i_min) / height;
    double eps  = 1.0e-5;
    struct c_complex c;
    int in_count = 0; 
//   Loop over grid of points in the complex plane which contains the Mandelbrot set,
//   testing each point to see whether it is inside or outside the set.    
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
