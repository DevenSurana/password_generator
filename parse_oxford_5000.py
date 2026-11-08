file = "oxford_5000_raw.txt"
fhandle = open(file, "r")

file2 = "oxford_5000.txt"
fhandle2 = open(file2, "w")
for line in fhandle:
    tmp = line.strip().split()[0]

    tmp_list = []
    for i in tmp:
        tmp_list.append(i)

    tmp_list[0] = tmp_list[0].upper()

    tmp = "".join(tmp_list)

    fhandle2.write(tmp+"\n")

fhandle.close()
fhandle2.close()