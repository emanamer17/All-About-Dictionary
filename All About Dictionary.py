student_data = {'id1':
{ 'name': ['Sara'],
 'class': ['V'],
 'subject_intergration': ['english, maths, science']},
'id2':
{ 'name': ['david'],
 'class': ['V'],
 'subject_intergration': ['english, maths, science']},
'id3':
{ 'name': ['Sara'],
 'class': ['V'],
 'subject_intergration': ['english, maths, science']},
'id4':
{ 'name': ['Surya'],
 'class': ['V'],
 'subject_intergration': ['english, maths, science']},
}
result = {}
for key,value in student_data.items():
    if value not in result.values():
        result[key] = value
print(result)
SPCMcountry_code = {'germany' :"+49",
                    'bahrain' :"+973",
                    'palestine':"+970",
                     'pakistan':"+92",
                     'dubai' :"+971",}
print("country code for germany -")
print(SPCMcountry_code.get('germany', 'not found'))
print("country code for japan -")
print(SPCMcountry_code.get('japan', 'not found'))



