  GNU nano 8.7.1                                                            program2.c
#include <stdio.h>
#include <omp.h>
int main(void)
{
  int n,thread;
  printf("Enter the number of tasks: ");
  scanf("%d",&n);
  printf("Enter the number of threads: ");
  scanf("%d",&thread);
  if (n<=0||thread<=0){
      printf("Please enter positive numbers.\n");
      return 1;
  }
  omp_set_num_threads(thread);
  #pragma omp parallel for schedule(static, 2)
  for (int i=0;i<n;i++){
      printf("Thread %d executes iteration %d\n",omp_get_thread_num(), i);
  }
  return 0;
}
