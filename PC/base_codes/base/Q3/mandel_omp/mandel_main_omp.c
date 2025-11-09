/*
**  PROGRAM: Mandelbrot set area
**
**  PURPOSE: Program to compute the area of a  Mandelbrot set.
**  COMPILE: gcc -g -Wall -fopenmp mandel_main.c -o mandel_main -lm
**           OR TO USE THE PROVIDED Makefile, ALWAYS USE THE FOLLOWING 
**           TWO COMMANDS 
**              make clean
**              make
**
**  USAGE:   Program runs with three arguments specifying  the width and 
**           height of the grid, and the number of threads, e.g.,
**           ./mandel_main 1000 1000 8
**           OR RUN USING THE PROVIDED Makefile BY USING COMMAND
**              make test       
**   
**  
*/

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <omp.h>

/*
 * Returns a timer 
*/
#ifdef _WIN32
#include <windows.h>
double et_sec() {
    LARGE_INTEGER frequency, counter; 
    QueryPerformanceFrequency(&frequency);
    QueryPerformanceCounter(&counter);
    return (double)counter.QuadPart / (double)frequency.QuadPart;
}
#else
#include <sys/time.h>
double et_sec() {
    struct timeval t;
    gettimeofday(&t, NULL);
    return ((double)t.tv_sec + (double)t.tv_usec*1.0e-6);
}
#endif

# define MAX_ITER 1000

struct c_complex{
   double r;
   double i;
};

int mandelbrot(struct c_complex c, int max_iter);
int mandlebrot_seq(double r_min, double r_max, double i_min, double i_max, int width, int height);
int mandlebrot_par(double r_min, double r_max, double i_min, double i_max, int width, int height);
#include "../mandel_helper.h"

#include "omp_mandel.c"

int main(int argc, char** argv){
    double start_s, elapsed_time_s; 
    double start_p, elapsed_time_p; 
    double region_area, estimate_area_s, estimate_area_p; 
    int in_cnt_s = 0, in_cnt_p = 0;
    
//    struct c_complex c;
    double real_min = -2.0, real_max = 1.0;
    double imag_min = -1.125, imag_max = 1.125;    
    
//    Read in the width and height of the grid from command line
    if(argc != 4){
		printf("<executable> <width height num_threads>\n");
		return EXIT_FAILURE;
	}
    int width = atoi(argv[1]);
    int height = atoi(argv[2]);
    int num_threads = atoi(argv[3]);

    /* CALL THE SEQUENTIAL FUNCTION AND MEASURE THE ELAPSED TIME */
    start_s = et_sec();
    in_cnt_s = mandlebrot_seq(real_min, real_max, imag_min, imag_max, width, height);
    elapsed_time_s = et_sec() - start_s; 
    
    /* CALL THE PARALLEL FUNCTION AND MEASURE THE ELAPSED TIME */
    omp_set_num_threads(num_threads);
    start_p = omp_get_wtime();
    in_cnt_p = mandlebrot_par(real_min, real_max, imag_min, imag_max, width, height);
    elapsed_time_p = omp_get_wtime() - start_p; 

//    Calculate the area of set and output the results    
    if(in_cnt_s == in_cnt_p) {
        printf("\nYay! The results for sequential and parallel functions ARE the same!\n");
        region_area = (real_max - real_min) * (imag_max - imag_min);
        estimate_area_s = region_area * ((double)in_cnt_s / (width * height));
        estimate_area_p = region_area * ((double)in_cnt_p / (width * height));
        printf("Sequential estimated Mandelbrot set area: %.6f\n", estimate_area_s);
        printf("Parallel estimated Mandelbrot set area: %.6f\n", estimate_area_p);
        printf("Seqential time: %10.6f\n", elapsed_time_s);
        printf("Parallel time: %10.6f\n", elapsed_time_p);
        printf("Speedup:  %10.6f\n", elapsed_time_s/elapsed_time_p);
    }
    else {        
        printf("Sorry! The results for sequential and parallel functions ARE NOT the same!\n");
        region_area = (real_max - real_min) * (imag_max - imag_min);
        estimate_area_s = region_area * ((double)in_cnt_s / (width * height));
        estimate_area_p = region_area * ((double)in_cnt_p / (width * height));
        printf("Sequential estimated Mandelbrot set area: %.6f\n", estimate_area_s);
        printf("Parallel estimated Mandelbrot set area: %.6f\n", estimate_area_p);
    }
    return EXIT_SUCCESS;
}