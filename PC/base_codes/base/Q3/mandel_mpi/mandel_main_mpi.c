/*
**  PROGRAM: Mandelbrot set area
**
**  PURPOSE: Program to compute the area of a  Mandelbrot set.
**
*   COMPILE: mpicc -g -Wall mandel_main.c -o mandel_main -lm
**           OR TO USE THE PROVIDED Makefile, ALWAYS USE THE FOLLOWING 
**           TWO COMMANDS 
**              make clean
**              make
**  RUN 1: mpiexec -n 4 ./mandel_main 1000 1000 
**         OR RUN USING THE PROVIDED Makefile BY USING COMMAND
**               make test       
**   
**  
*/

#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <mpi.h>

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

int test_point(struct c_complex c, int max_iter);
int mandlebrot_seq(double r_min, double r_max, double i_min, double i_max, int width, int height);

#include "../mandel_helper.h"

int main(int argc, char** argv){
    double start_s, elapsed_time_s; 
    double start_p, elapsed_time_p; 
    double region_area, estimate_area_s, estimate_area_p; 
    int in_cnt_s = 0, in_cnt_p = 0;
    
    struct c_complex c;
    double real_min = -2.0, real_max = 1.0;
    double imag_min = -1.125, imag_max = 1.125;   

    int my_rank, comm_size;
    MPI_Init(&argc, &argv);
    MPI_Comm_size(MPI_COMM_WORLD, &comm_size);
    MPI_Comm_rank(MPI_COMM_WORLD, &my_rank);
    
    if(argc != 3) {
        if(!my_rank){
            fprintf(stderr, "Command line input required: %s <width height>\n", argv[0]);
        }
        MPI_Finalize();
        exit(EXIT_FAILURE);
    }
//    Read in the width and height of the grid from command line
    int width = atoi(argv[1]);
    int height = atoi(argv[2]);
    

    start_p = MPI_Wtime();
    // TODO: YOUR CODE GOES HERE //
    /* 1. COMPLETE THE MAIN MPI CODE WITHIN THE FOLLOWING PAIR OF mpi TIMING FUNCTION CALLS!
     * 2. YOUR GOAL IS TO COMPUTE in_cnt_p IN PARALLEL. in_cnt_p WILL BE COMPARED AGAINST 
     * in_cnt_s, WHICH IS COMPUTED IN SERIAL, FOR CORRECTNESS CHECK. 
     * 3. YOU MAY WRITE CODE OUTSIDE THIS REGION TOO, E.G., TO DECLARE VARIABLES OR INTIALIZE
     * SOME VARIABLE ETC.
     * 4. YOU MAY WRITE A SEPARATE FUNCTION IN THIS FILE, AND THEN CALL THE FUNCTION 
     * HERE TOO.
     * */
   
    
    elapsed_time_p = MPI_Wtime() - start_p; 
  
    /* DO NOT MODIFY THE REMAINDER OF THE CODE!! 
     * THE CODE IN THE FOLLOWING HEADER FILE IS FOR 
     * CORRECTNESS ASSERTION AND BENCHMARKING 
     * AGAINST THE SERIAL COMPUTATION
     * */
    #include "debug_snippet.h"
    MPI_Finalize(); 
    return EXIT_SUCCESS;
}
