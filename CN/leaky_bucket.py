capacity = 4
flow_rate = 3
packet_size = [2, 4, 4, 5, 3]

accept, sent, remaining = [], [], []
current_remaining = 0

for i in packet_size:
    if current_remaining + i <= capacity:
        accept.append(i)

        current_remaining += i

        if current_remaining <= flow_rate:
            sent.append(current_remaining)
            current_remaining = 0
        else:
            sent.append(flow_rate)
            current_remaining -= flow_rate

        remaining.append(current_remaining)

    else:
        accept.append("Dropped")
        sent.append(0)
        remaining.append(current_remaining)                  

print("i\t a[i]\t accept\t sent\t remaining")

for i in range(len(packet_size)):
    print(i+1, "\t", packet_size[i], "\t", accept[i], "\t", sent[i], "\t", remaining[i])
    
