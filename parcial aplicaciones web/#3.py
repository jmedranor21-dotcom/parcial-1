def analiar_texto(*args, **kwargs):
            texto_completo = "".join(args)
            
            if kwargs.get("contar_vocales", False):
                vocales = "aeiouAEIOU"
                total_vocales = sum(1 for letra in texto_completo if letra in vocales)
                print("cantidad de vocales:", total_vocales)
                
            if kwargs.get("contar_palabras", False):
                total_palabras = len(texto_completo.split())
                print("cantidad de palabras :", total_palabras)