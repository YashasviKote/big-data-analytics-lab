
#include <stdio.h>
#include <mpi.h>

int main(int argc, char *argv[])
{
    int rank, size;
    int value, sum, max, min, product;

    // Initialize MPI
    MPI_Init(&argc, &argv);

    // Get process rank and total number of processes
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    // Each process gets a value based on its rank
    value = rank + 1;

    // MPI_Reduce: calculate results at root process 0
    MPI_Reduce(&value, &sum, 1, MPI_INT,
               MPI_SUM, 0, MPI_COMM_WORLD);

    MPI_Reduce(&value, &max, 1, MPI_INT,
               MPI_MAX, 0, MPI_COMM_WORLD);

    MPI_Reduce(&value, &min, 1, MPI_INT,
               MPI_MIN, 0, MPI_COMM_WORLD);

    MPI_Reduce(&value, &product, 1, MPI_INT,
               MPI_PROD, 0, MPI_COMM_WORLD);

    if (rank == 0) {
        printf("Sum using Reduce: %d\n", sum);
        printf("Max using Reduce: %d\n", max);
        printf("Min using Reduce: %d\n", min);
        printf("Product using Reduce: %d\n", product);
    }

    // MPI_Allreduce: results are available to every process
    MPI_Allreduce(&value, &sum, 1, MPI_INT,
                  MPI_SUM, MPI_COMM_WORLD);

    MPI_Allreduce(&value, &max, 1, MPI_INT,
                  MPI_MAX, MPI_COMM_WORLD);

    MPI_Allreduce(&value, &min, 1, MPI_INT,
                  MPI_MIN, MPI_COMM_WORLD);

    MPI_Allreduce(&value, &product, 1, MPI_INT,
                  MPI_PROD, MPI_COMM_WORLD);

    printf("Process %d: Allreduce SUM = %d, MAX = %d, "
           "MIN = %d, PROD = %d\n",
           rank, sum, max, min, product);

    // Finalize MPI
    MPI_Finalize();

    return 0;
}
