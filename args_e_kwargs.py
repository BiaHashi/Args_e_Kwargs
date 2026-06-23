def mostrar_itens(*args):
    for item in args:
        print(f"Você levou: {item}")
mostrar_itens("Videogames", "Livros", "Roupas")

def mostrar_itens_etiquetados(**kwargs):
    
    for chave, valor in kwargs.items():
        print(f"{chave.capitalize()}: {valor}")
mostrar_itens_etiquetados(jogo="Rayman", livro="Percy Jackson", roupas="Da banda Queen")

def mochila(*args,**kwargs):
    print("Iten sem etiqueta:", args)
    print("Itens com etiqueta:", kwargs)

mochila("Caderno", "Estojo", "Canetas e lápis", livros="Matemática, História, Geografia, Ciências e Português", distracao="Sudoku")