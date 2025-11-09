// Recursive parallel sum
/* TODO: COMPLETE THE PARALLEL RECURSIVE SUM FUNCTION HERE
 * */
double par_sum(double* arr, int start, int end, int depth) {
    int len = end - start + 1;
    
    // Base case: compute sequentially for small arrays
    if (len <= 5000 || depth > 5) { // cutoff for small segments
        return seq_sum(arr, start, end);
    }

    int mid = start + (end - start) / 2;
    double left_sum, right_sum;

    // Create tasks for left and right halves
    #pragma omp task shared(left_sum)
    {
        left_sum = par_sum(arr, start, mid, depth + 1);
    }


    #pragma omp task shared(right_sum)
    {
    right_sum = par_sum(arr, mid + 1, end, depth + 1);
    }

    #pragma omp taskwait
    return left_sum + right_sum;
}

