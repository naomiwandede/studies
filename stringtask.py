
name = " JOhn ."
clean_name = name.strip().lower().strip(".")
print(clean_name)


sentence_one = "The Dog Breed is German Shepherd"
result_one = sentence_one[8:23]
print(result_one)

sentence_two = "Defeats for the Clinton forces, this was her moment of triumph"
result_two = sentence_two [16:30]
print(result_two)


sentence = "The lazy dog; ran so fast; it hit the wall."
part = sentence.split(";")
print(part)
lenght = part
print(len(part))

first_name= "Joh.n"
last_name= "Do,e"
print(first_name.replace(".",'')  +" "+ last_name.replace(",",''))