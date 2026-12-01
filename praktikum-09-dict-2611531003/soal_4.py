all_students = input('Jumlah mahasiswa:').split()
submitted = input('Jumlah yang mengumpulkan:').split()

set_students = set(all_students)
set_submitted = set(submitted)

count_submitted = len(set_students & set_submitted)
not_submitted = set_students - set_submitted

print('Submitted: ', count_submitted, 'students')
print('Not submitted: ', len(not_submitted), 'students')

for student in all_students:
    if student not in set_submitted:
        print(student)