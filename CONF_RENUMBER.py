number = 5
count = 0
index = 39

with open("conf_.gro", "rt",encoding="utf-8") as fin:
    with open("conf__.gro", "wt", encoding="utf-8") as fout:
        for line in fin:
            #print(line)
            if "SOL" in line:
                count += 1
                x = line.find("SOL")
            #     print(line[x+12],line[x+16])
            #     print(str(number) + line[x:])
            
            #     print(number)
            # print(line)
                newline = str(number) + line[x:]
                newline = newline.split()
                newline[2] = str(index)
                #print(newline)
                newline = '\t'.join(newline)
                print(newline)
                fout.write("\t" + ' \t' + newline +"\n")
            else:
                line = line.split()
                line = "\t".join(line)
                
                fout.write("\t" + ' \t' +line + "\n")
            if count == 4:
                number += 1
                index += 1
                count = 0

                
            
        