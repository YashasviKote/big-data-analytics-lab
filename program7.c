
#include <stdio.h>
#include <mpi.h>

int main(int argc, char *argv[])
{
    int rank;
    int data = 0;

    // Initialize MPI environment
    MPI_Init(&argc, &argv);

    // Get the rank of each process
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);

    // Root process initializes the data
    if (rank == 0) {
        data = 100;
    }

    // Broadcast data from process 0 to all processes
    MPI_Bcast(&data, 1, MPI_INT, 0, MPI_COMM_WORLD);

    // Display the received data
    printf("Process %d received data: %d\n", rank, data);

    // Finalize MPI
    MPI_Finalize();

    return 0;
}
