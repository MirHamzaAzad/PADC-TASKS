"""
Chapter 4 - Recipe 1: Hello World with MPI (Cluster Node Discovery)
Book Reference: Chapter04/helloworld_MPI.py

Real-World Scenario:
When a distributed e-commerce analytics cluster boots up, every compute node
initializes MPI (`MPI.COMM_WORLD`), identifies its rank, total cluster size,
and host machine name, and announces its role (Master Coordinator vs Worker).

Run with:
    mpiexec -n 4 python 01_mpi_hello_cluster_nodes.py
"""

from mpi4py import MPI


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()
    host = MPI.Get_processor_name()

    role = "Cluster Coordinator (Master)" if rank == 0 else f"Analytics Worker #{rank}"
    print(f"[Node Rank {rank}/{size - 1}] Host='{host}' | Role: {role} | Status: ONLINE")


if __name__ == "__main__":
    main()
