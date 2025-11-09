#include <stdio.h>
#include <stdlib.h>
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

int main(int argc, char** argv) {
    int *data;
    int local_max, local_min; 
    int global_max, global_min; 
    
    int my_rank, comm_size;
    MPI_Init(&argc, &argv);
    MPI_Comm_size(MPI_COMM_WORLD, &comm_size);
    MPI_Comm_rank(MPI_COMM_WORLD, &my_rank);    
    
    if(argc != 2) {
        if(!my_rank){
            fprintf(stderr, "Command line input required: %s <num_elements>\n", argv[0]);
        }
        MPI_Finalize();
        exit(EXIT_FAILURE);
    }
	int n=atoi(argv[1]);
    data=(int*)malloc(sizeof(int)*n);
	/*generate the array*/    
    //srand(my_rank*2+2025);
    int tmp1 = 1<<16; 
    int tmp2 = 1<<8;
	for(int i=0; i<n; i++){
		data[i]=rand()% (my_rank+tmp1) - rand() % tmp2;
	}
    
     // TODO: YOUR CODE GOES HERE //
     /* 
     * YOU MAY WRITE SEPARATE FUNCTIONS IN THIS FILE, AND THEN CALL THE FUNCTIONS 
     * HERE TOO.
     */

     // Find local min and max
     int local_min = data[0];
     int local_max = data[0];
     for(int i = 1; i < n; i++) {
         if(data[i] < local_min) {
             local_min = data[i];
         }
         if(data[i] > local_max) {
             local_max = data[i];
         }
     }
     // Reduce to find global min and max
     MPI_Reduce(&local_min, &global_min, 1, MPI_INT, MPI_MIN, 0, MPI_COMM_WORLD);
     MPI_Reduce(&local_max, &global_max, 1, MPI_INT, MPI_MAX, 0, MPI_COMM_WORLD);   

    //Output based on rank
    if(my_rank == 0) {
        printf("Global Min: %d, Global Max: %d\n", global_min, global_max);
    } else {
        printf("Rank %d: Local Min: %d, Local Max: %d\n", my_rank, local_min, local_max);
    }

    free(data);
    MPI_Finalize();
    return EXIT_SUCCESS;    
}