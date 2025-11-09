P1=mandel_main_mpi
#P2=matrix_par_sum
#P3=square
#P4=merge_sort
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
	$(MPICC) $(CCFLAGS) -DDEBUG=1 $(P1).c -o $(P1) $(LIBS)
	
test: $(P1)
	@for NP in 1 2 4 8 12; do \
		echo "Running with $$NP MPI process(es)..."; \
		mpiexec -n $$NP ./$(P1) $(ARGS); \
		echo "----------------------------------"; \
		sleep 1s;\
	done
	
clean:
	rm -f $(P1)
