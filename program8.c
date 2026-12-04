
#include <stdio.h>
#include <mpi.h>

int main(int argc, char *argv[])
{
    int rank, size;
    int send_data[4] = {10, 20, 30, 40};
    int recv_data;
    int gathered_data[4];

    // Initialize MPI
    MPI_Init(&argc, &argv);

    // Get process rank and total number of processes
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    if (size != 4) {
        if (rank == 0) {
            printf("Please run the program with 4 processes.\n");
        }

        MPI_Finalize();
        return 0;
    }

    // Scatter one element to each process
    MPI_Scatter(send_data, 1, MPI_INT,
                &recv_data, 1, MPI_INT,
                0, MPI_COMM_WORLD);

    printf("Process %d received: %d\n", rank, recv_data);

    // Process each received value
    recv_data = recv_data + 1;

    // Gather processed values at process 0
    MPI_Gather(&recv_data, 1, MPI_INT,
               gathered_data, 1, MPI_INT,
               0, MPI_COMM_WORLD);

    // Display gathered values at root process
    if (rank == 0) {
        printf("Gathered data: ");

        for (int i = 0; i < size; i++) {
            printf("%d ", gathered_data[i]);
        }

        printf("\n");
    }

    // Finalize MPI
    MPI_Finalize();

    return 0;
}
