import os
os.system("rd /s corpus-medical_snt")
os.mkdir("corpus-medical_snt")
# le fichier "Alphabet.txt" est utilisee ici pour definir les caracteres valides dans les fichiers d'entree et normaliser le texte.
# Il est chargee dans la phase de preparation avant la normalization et avant l'execution des commandes UNITEX.
# Par exemple, il peut contenir des caracteres speciaux ou des accents qui doivent etre pris en compte lors de l'analyse.
# Exemple : Si "é" doit etre converti en "e", cela sera precise dans "Alphabet.txt".
os.system("UnitexToolLogger Tokenize corpus-medical.snt -a Alphabet.txt")
os.system("UnitexToolLogger Normalize corpus-medical.txt -r Norm.txt")
os.system("UnitexToolLogger Compress subst.dic")
os.system("UnitexToolLogger Dico -t corpus-medical.snt -a Alphabet.txt subst.bin Dela_fr.bin")
os.system("UnitexToolLogger Grf2Fst2 posologie.grf")
os.system("UnitexToolLogger Locate -t corpus-medical.snt posologie.fst2 -a alphabet.txt -L -I --all")
os.system("UnitexToolLogger Concord corpus-medical_snt/concord.ind -f \"Courrier new\" -s 12 -l 40 -r 55")