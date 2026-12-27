def clean_dataset(data):
    cleaned_data=[]
    rejected=0
    
    for i in data:
          if i is None:
                rejected+=1
                continue
          if  i<0:
                rejected+=1
                continue
          cleaned_data.append(i)
    return cleaned_data,rejected
def calculate_avg(data):
      
     if len(data)==0:
          return 0
     average=sum(data)/len(data) 
     return average  
data = [25, -10, 45, None, 78, -5, 92, 0]
cleaned, rejected = clean_dataset(data)
average = calculate_avg(cleaned)

print("Original dataset:", data)
print("Cleaned dataset:", cleaned)
print("Valid entries:", len(cleaned))
print("Rejected entries:", rejected)
print("Average:", average)

    
