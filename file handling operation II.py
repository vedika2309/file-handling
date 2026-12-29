file_read = open(r'C:\Users\Admin\Desktop\VEDIKA\coding ACP\file handling\codingal.txt', 'r')
print("file in read mode")
print(file_read.read())
file_read.close()

file_write = open(r'C:\Users\Admin\Desktop\VEDIKA\coding ACP\file handling\codingal.txt', 'w')
file_write.write = (" file in write mode ....")
file_write.write = ("Hi! I am penguin. I am 1 year old")
file_write.close()

file_append = open(r'C:\Users\Admin\Desktop\VEDIKA\coding ACP\file handling\codingal.txt', 'a')
file_append.write("\n File in append mode ")
file_append.write("Hi! I am penguin. I am 1 year old")
file_append.close()