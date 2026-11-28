import statistics
number_of_list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

total_sum=sum(number_of_list)
average = statistics.mean(number_of_list)
median = statistics.median(number_of_list)
mode = statistics.multimode(number_of_list)

print(f"sum:{total_sum}")
print(f"average:{average}")
print(f"median:{median}")
print(f"mode:{mode}")


