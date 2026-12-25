"""
Chapter 4 - Recipe 9: Optimizing Communication with Virtual Cartesian Topologies
Book Reference: Chapter04/virtualTopology.py

Real-World Scenario:
A Smart City / Agricultural Weather Monitoring Network arranges distributed
sensor nodes on a 2D Cartesian grid (`Create_cart`). Each sensor station:
1. Discovers its `(row, col)` grid coordinate via `Get_coords()`.
2. Finds its 4 immediate geographic neighbors (`NORTH`, `SOUTH`, `WEST`, `EAST`)
   via `Shift()`.
3. Exchanges local temperature readings with its neighbors to compute a
   spatially smoothed regional temperature estimate (like a 2D stencil update).

Run with:
    mpiexec -n 4 python 09_virtual_topology_weather_sensor_grid.py
    mpiexec -n 9 python 09_virtual_topology_weather_sensor_grid.py
"""

import numpy as np
from mpi4py import MPI

NORTH = 0
SOUTH = 1
WEST = 2
EAST = 3


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    grid_rows = int(np.floor(np.sqrt(size)))
    grid_cols = size // grid_rows

    if rank == 0:
        print(
            f"Building {grid_rows} x {grid_cols} periodic 2D Weather Sensor Grid "
            f"(using {grid_rows * grid_cols}/{size} processes)...\n"
        )

    cart_comm = comm.Create_cart(
        dims=(grid_rows, grid_cols),
        periods=(True, True),
        reorder=True,
    )

    if cart_comm == MPI.COMM_NULL:
        print(f"[Rank {rank}] Not included in the {grid_rows}x{grid_cols} Cartesian grid.")
        return

    cart_rank = cart_comm.Get_rank()
    my_row, my_col = cart_comm.Get_coords(cart_rank)

    neighbors = [0, 0, 0, 0]
    neighbors[NORTH], neighbors[SOUTH] = cart_comm.Shift(0, 1)
    neighbors[WEST], neighbors[EAST] = cart_comm.Shift(1, 1)

    # Local sensor temperature in Celsius (varies across grid positions)
    local_temp = round(28.0 + (my_row * 1.8) + (my_col * 0.9), 2)

    # Exchange temperature with all 4 cardinal neighbors using symmetric,
    # deadlock-free sendrecv pairs (send NORTH / recv SOUTH, etc.)
    temp_from_south = cart_comm.sendrecv(
        local_temp, dest=neighbors[NORTH], sendtag=0, source=neighbors[SOUTH], recvtag=0
    )
    temp_from_north = cart_comm.sendrecv(
        local_temp, dest=neighbors[SOUTH], sendtag=1, source=neighbors[NORTH], recvtag=1
    )
    temp_from_east = cart_comm.sendrecv(
        local_temp, dest=neighbors[WEST], sendtag=2, source=neighbors[EAST], recvtag=2
    )
    temp_from_west = cart_comm.sendrecv(
        local_temp, dest=neighbors[EAST], sendtag=3, source=neighbors[WEST], recvtag=3
    )

    neighbor_temps = [temp_from_north, temp_from_south, temp_from_west, temp_from_east]
    smoothed_temp = round((local_temp + sum(neighbor_temps)) / 5.0, 2)

    print(
        f"[Sensor Rank {cart_rank} @ ({my_row},{my_col})] Local={local_temp:.1f}C | "
        f"Neighbors(N={neighbors[NORTH]}, S={neighbors[SOUTH]}, W={neighbors[WEST]}, E={neighbors[EAST]}) | "
        f"Smoothed Temp={smoothed_temp:.2f}C"
    )


if __name__ == "__main__":
    main()
