P1=mpi_max_min
INC=../Common
NVCCFLAGS=-I$(INC) --gpu-architecture=compute_61 --gpu-code=sm_61
CCFLAGS=-g -Wall
OMPFLAG=-fopenmp
LIBS=-lm
CC=gcc
MPICC=mpicc
NVCC=nvcc
PRE=mpiexec -n
PROCS=(1 2 4 8 12)
ARGS=1000 1000

all: $(P1)

$(P1): $(P1).c
	$(MPICC) $(CCFLAGS) $(P1).c -o $(P1)
	
test: $(P1)
	@for NP in 4 8 16; do \
		echo "Running with $$NP MPI process(es)..."; \
		for NE in 400 4000 12000; do \
			echo "Running with $$NE Elements..."; \
			mpiexec -n $$NP ./$(P1) $$NE; \
			echo "----------------------------------"; \
			sleep 1s;\
		done; \
		echo "Finished loop for $$NP processes"; \
		echo "==============================="; \
	done
	
clean:
	rm -f $(P1)
