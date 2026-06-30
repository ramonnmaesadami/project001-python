def get_hints(layer):
   if layer == "ENERGIA":
       # Evite o excesso de aparelhos na mesma tomada!
       return "S _ _ _ _ _ _ _ _ A"

   elif layer == "ASFIXIA":
       # Se o sistema travar por engasgo, use a manobra do Dr. Henry...
       return "H _ _ _ _ _ _ H"

   elif layer == "REGISTRO":
       # O 'commit' oficial de um acidente é uma sigla de 3 letras.
       return "C _ T"