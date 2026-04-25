def procure_pela_chave(caixa):
    for item in caixa:
        if item.e_uma_caixa():
            chave = procure_pela_chave(item) #se o item for outra caixa ele chama a função novamente (recursão)
            if chave:
                return chave
        elif item.e_uma_chave():
            return item
    
    return None #Caso não encontre nada dentro da caixa