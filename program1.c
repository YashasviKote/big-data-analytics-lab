#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

#define SIZE 100000

// Merge two sorted parts of the array
void merge(int arr[], int left, int mid, int right)
{
    int i, j, k;
    int n1 = mid - left + 1;
    int n2 = right - mid;

    int *L = malloc(n1 * sizeof(int));
    int *R = malloc(n2 * sizeof(int));

    if (L == NULL || R == NULL) {
        fprintf(stderr, "Memory allocation failed\n");
        free(L);
        free(R);
        exit(EXIT_FAILURE);
    }

    for (i = 0; i < n1; i++)
        L[i] = arr[left + i];

    for (j = 0; j < n2; j++)
        R[j] = arr[mid + 1 + j];

    i = 0;
    j = 0;
    k = left;

    while (i < n1 && j < n2)
        arr[k++] = (L[i] <= R[j]) ? L[i++] : R[j++];

    while (i < n1)
        arr[k++] = L[i++];

    while (j < n2)
        arr[k++] = R[j++];

    free(L);
    free(R);
}

// Sequential merge sort
void serialMergeSort(int arr[], int left, int right)
{
    if (left < right) {
        int mid = left + (right - left) / 2;

        serialMergeSort(arr, left, mid);
        serialMergeSort(arr, mid + 1, right);

        merge(arr, left, mid, right);
    }
}

// Parallel merge sort using OpenMP sections
void parallelMergeSort(int arr[], int left, int right, int depth)
{
    if (left < right) {
        int mid = left + (right - left) / 2;

        if (depth < 4) {
            #pragma omp parallel sections
            {
                #pragma omp section
                parallelMergeSort(arr, left, mid, depth + 1);

                #pragma omp section
                parallelMergeSort(arr, mid + 1, right, depth + 1);
            }
        } else {
            // Use sequential sorting beyond the depth limit
            serialMergeSort(arr, left, mid);
            serialMergeSort(arr, mid + 1, right);
        }

        merge(arr, left, mid, right);
    }
}

int main(void)
{
    int *arr_serial = malloc(SIZE * sizeof(int));
    int *arr_parallel = malloc(SIZE * sizeof(int));

    if (arr_serial == NULL || arr_parallel == NULL) {
        fprintf(stderr, "Memory allocation failed\n");
        free(arr_serial);
        free(arr_parallel);
        return EXIT_FAILURE;
    }

    // Enable nested OpenMP parallel regions
    omp_set_max_active_levels(5);

    // Initialize both arrays with identical random values
    srand(42);

    for (int i = 0; i < SIZE; i++) {
        int value = rand() % 100000;
        arr_serial[i] = value;
        arr_parallel[i] = value;
    }

    // Sequential execution
    double start_serial = omp_get_wtime();

    serialMergeSort(arr_serial, 0, SIZE - 1);

    double end_serial = omp_get_wtime();
    double time_serial = end_serial - start_serial;

    // Parallel execution
    double start_parallel = omp_get_wtime();

    parallelMergeSort(arr_parallel, 0, SIZE - 1, 0);

    double end_parallel = omp_get_wtime();
    double time_parallel = end_parallel - start_parallel;

    // Verify that both results are identical
    int correct = 1;

    for (int i = 0; i < SIZE; i++) {
        if (arr_serial[i] != arr_parallel[i]) {
            correct = 0;
            break;
        }
    }

    printf("Number of elements: %d\n", SIZE);
    printf("Number of OpenMP threads available: %d\n",
           omp_get_max_threads());
    printf("Sequential Merge Sort Time: %.6f seconds\n",
           time_serial);
    printf("Parallel Merge Sort Time: %.6f seconds\n",
           time_parallel);
    printf("Sorting verification: %s\n",
           correct ? "PASSED" : "FAILED");

    free(arr_serial);
    free(arr_parallel);

    return correct ? EXIT_SUCCESS : EXIT_FAILURE;
}
