
#include <stdio.h>
#include <omp.h>

// Function to check whether a number is prime
int is_prime(int n)
{
    if (n < 2)
        return 0;

    for (int i = 2; i * i <= n; i++) {
        if (n % i == 0)
            return 0;
    }

    return 1;
}

int main(void)
{
    int n = 10000000;
    long long serial_count = 0;
    long long parallel_count = 0;
    double start, end;
    double serial_time, parallel_time;

    printf("Enter the range (n): ");

    if (scanf("%d", &n) != 1) {
        printf("Invalid input. Please enter an integer.\n");
        return 1;
    }

    if (n < 1) {
        printf("Please enter a positive number.\n");
        return 1;
    }

    printf("\nFinding prime numbers from 1 to %d\n", n);

    // Sequential execution
    start = omp_get_wtime();

    for (int i = 1; i <= n; i++) {
        serial_count += is_prime(i);
    }

    end = omp_get_wtime();
    serial_time = end - start;

    // Parallel execution using OpenMP
    start = omp_get_wtime();

    #pragma omp parallel for reduction(+:parallel_count)
    for (int i = 1; i <= n; i++) {
        parallel_count += is_prime(i);
    }

    end = omp_get_wtime();
    parallel_time = end - start;

    // Display results
    printf("\nSequential execution time: %.6f seconds\n",
           serial_time);

    printf("Parallel execution time: %.6f seconds\n",
           parallel_time);

    printf("Sequential prime count: %lld\n", serial_count);
    printf("Parallel prime count: %lld\n", parallel_count);

    if (serial_count == parallel_count)
        printf("Verification: PASSED\n");
    else
        printf("Verification: FAILED\n");

    return 0;
}
