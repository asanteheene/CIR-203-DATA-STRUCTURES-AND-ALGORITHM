patient_tuple = ('Asante Hene','22','96/72','71 bpm')
print(patient_tuple,"\n")
print("Age of the patient is", patient_tuple[1],"and his heart rate is", patient_tuple[3],"\n")
print("Tuples are suitable for storing patient vitals because they are immutable, ensuring data integrity, and allow grouping related information in a fixed order.\n")
patient_list = list(patient_tuple)
patient_list[3] = '73 bpm'
patient_list=tuple(patient_list)
print("The updated patient tuple is",patient_list,"\n")
patient_tuple1 = (
    ('Asante Hene', '22', '96/72', '73 bpm'),
    ('Deric Kelvin', '29', '120/80', '75 bpm'),
    ('Alice Achieng', '34', '110/70', '72 bpm'),
    ('Musa Emryn', '40', '130/85', '78 bpm'),
    ('Grace Njeri', '27', '115/75', '74 bpm')
)
print(patient_tuple1,"\n")
names = [patient[0] for patient in patient_tuple1]
print("The patient names are", names, "\n")


