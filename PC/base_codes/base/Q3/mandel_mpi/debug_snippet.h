/* 
 * DO NOT MODIFY THE CODE IN THIS FILE 
 * */
#ifndef DEBUG_SNIPPET_H   // If DEBUG_SNIPPET_H has NOT been defined yet...
#define DEBUG_SNIPPET_H   // Define it now
#if DEBUG
//    Calculate area of set and output the results    
    if(!my_rank) {
        start_s = et_sec();
        in_cnt_s = mandlebrot_seq(real_min, real_max, imag_min, imag_max, width, height);
        elapsed_time_s = et_sec() - start_s; 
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
    }
#endif
#endif // DEBUG_SNIPPET_H