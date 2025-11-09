P1=recursive_sum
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
	$(CC) $(CCFLAGS) $(OMPFLAG) $(P1).c -o $(P1) $(LIBS)
	
test: $(P1)
	@for NP in 4 8 16; do \
		echo "Running with $$NP OpenMP threads..."; \
		for NE in 500000 1000000; do \
			echo "Running with $$NE Elements..."; \
			./$(P1) $$NE $$NP; \
			echo "----------------------------------"; \
			sleep 1s;\
		done; \
		echo "Finished loop for $$NP threads"; \
		echo "==============================="; \
	done
	
clean:
	rm -f $(P1)
