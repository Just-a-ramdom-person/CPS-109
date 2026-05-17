import numpy as np
hands = ["High_Card","One_Pair","Two_Pair","Three_of_a_Kind","Straight","Flush","Full_House,","Four_of_a_Kind","Straight_Flush","Royal_Flush"]

hands2 = hands.copy()

np.random.shuffle(hands2)
print(hands2)
print(hands)