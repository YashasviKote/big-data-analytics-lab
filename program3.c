
#include <stdio.h>
#include <omp.h>
#include <time.h>

// Sequential Fibonacci function
long long ser_fib(int n)
{
    if (n < 2)
        return n;

    return ser_fib(n - 1) + ser_fib(n - 2);
}

// Parallel Fibonacci function using OpenMP tasks
long long fib(int n)
{
    if (n < 2)
        return n;

    // Use sequential calculation for smaller values
    if (n < 20)
        return ser_fib(n);

    long long x, y;

    #pragma omp task shared(x) firstprivate(n)
    x = fib(n - 1);

    #pragma omp task shared(y) firstprivate(n)
    y = fib(n - 2);

    #pragma omp taskwait

    return x + y;
}

int main(void)
{
    int n;
    long long result;
    double start, end, cpu_time;

    printf("Enter the value of n: ");

    if (scanf("%d", &n) != 1) {
        printf("Invalid input. Please enter an integer.\n");
        return 1;
    }

    if (n < 0 || n > 40) {
        printf("Please enter n between 0 and 40.\n");
        return 1;
    }

    // Parallel Fibonacci calculation
    start = omp_get_wtime();

    #pragma omp parallel
    {
        #pragma omp single
        result = fib(n);
    }

    end = omp_get_wtime();
    cpu_time = end - start;

    printf("Fibonacci(%d) = %lld\n", n, result);
    printf("Time used in parallel mode = %.6f seconds\n",
           cpu_time);

    // Sequential Fibonacci calculation
    start = omp_get_wtime();

    result = ser_fib(n);

    end = omp_get_wtime();
    cpu_time = end - start;

    printf("Fibonacci(%d) = %lld\n", n, result);
    printf("Time used in sequential mode = %.6f seconds\n",
           cpu_time);

    return 0;
}

