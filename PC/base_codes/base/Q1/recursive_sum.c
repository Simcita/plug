#include <omp.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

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

#define PI 3.141592653589793

// Sequential sum for small arrays
double seq_sum(double* arr, int start, int end) {
    double sum = 0.0;
    for (int i = start; i <= end; i++) {
        sum += arr[i];
    }
    return sum;
}

// Generate the series terms: (-1)^k / (2k+1)
void gen_series(double* arr, int n) {
    for (int k = 0; k < n; k++) {
        arr[k] = (k % 2 == 0 ? 1.0 : -1.0) / (2.0 * k + 1.0);
    }
}

double par_sum(double* arr, int start, int end, int depth);
#include "par_recursive_sum.c"

// Parallel computation
double recursive_sum(double* arr, int n, int num_threads) {
    double result;
    omp_set_num_threads(num_threads);
    #pragma omp parallel
    {
        #pragma omp single
        result = par_sum(arr, 0, n - 1, 0);
    }
    return result;
}


int main(int argc, char **argv) {
    int n; // Number of terms
    int num_threads; // Number of threads
    
    
    if(argc != 3) {
        fprintf(stderr, "Command line input required: %s <num_elements num_threads>\n", argv[0]);
    }
    n = atoi(argv[1]);    
    double* arr = (double*)malloc(n * sizeof(double));
    
    num_threads = atoi(argv[2]);

    // Generate the series terms
    gen_series(arr, n);
    
    double start = et_sec();
    double sum_s = seq_sum(arr, 0, n-1);
    double elapsed_time_s = et_sec() - start; 

    start = omp_get_wtime();
    double sum = recursive_sum(arr, n, num_threads);
    double elapsed_time_p = omp_get_wtime() - start;

    // Print result and compare to pi/4
    printf("Sum of %d terms: %.8f\n", n, sum);
    printf("Error: %10.8f\n", fabs(PI/4.0 - sum));
    printf("Time taken: seq -- %10.6f seconds\n", elapsed_time_s);
    printf("Time taken: par -- %10.6f seconds\n", elapsed_time_p);
    printf("Speedup: %8.4f\n", elapsed_time_s/elapsed_time_p);

    free(arr);
    return 0;
}