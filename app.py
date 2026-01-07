from flask import Flask, jsonify, request


app= Flask(__name__)
livros_sci_fi = [
    {"id": 1, "titulo": "O Jogo do Exterminador", "autor": "Orson Scott Card", "lancamento": 1985},
    {"id": 2, "titulo": "Duna", "autor": "Frank Herbert", "lancamento": 1965},
    {"id": 3, "titulo": "O Guia do Mochileiro das Galáxias", "autor": "Douglas Adams", "lancamento": 1979},
    {"id": 4, "titulo": "Fahrenheit 451", "autor": "Ray Bradbury", "lancamento": 1953},
    {"id": 5, "titulo": "1984", "autor": "George Orwell", "lancamento": 1949},
    {"id": 6, "titulo": "Admirável Mundo Novo", "autor": "Aldous Huxley", "lancamento": 1932},
    {"id": 7, "titulo": "Fundação", "autor": "Isaac Asimov", "lancamento": 1951},
    {"id": 8, "titulo": "Androides Sonham com Ovelhas Elétricas?", "autor": "Philip K. Dick", "lancamento": 1968},
    {"id": 9, "titulo": "A Máquina do Tempo", "autor": "H.G. Wells", "lancamento": 1895},
    {"id": 10, "titulo": "Neuromancer", "autor": "William Gibson", "lancamento": 1984},
    {"id": 11, "titulo": "Eu, Robô", "autor": "Isaac Asimov", "lancamento": 1950},
    {"id": 12, "titulo": "Um Estranho numa Terra Estranha", "autor": "Robert A. Heinlein", "lancamento": 1961},
    {"id": 13, "titulo": "Jurassic Park", "autor": "Michael Crichton", "lancamento": 1990},
    {"id": 14, "titulo": "2001: Uma Odisseia no Espaço", "autor": "Arthur C. Clarke", "lancamento": 1968},
    {"id": 15, "titulo": "O Restaurante no Fim do Universo", "autor": "Douglas Adams", "lancamento": 1980},
    {"id": 16, "titulo": "A Guerra dos Mundos", "autor": "H.G. Wells", "lancamento": 1898},
    {"id": 17, "titulo": "Orador dos Mortos", "autor": "Orson Scott Card", "lancamento": 1986},
    {"id": 18, "titulo": "As Crônicas Marcianas", "autor": "Ray Bradbury", "lancamento": 1950},
    {"id": 19, "titulo": "Hyperion", "autor": "Dan Simmons", "lancamento": 1989},
    {"id": 20, "titulo": "Matadouro-Cinco", "autor": "Kurt Vonnegut", "lancamento": 1969},
    {"id": 21, "titulo": "A Mão Esquerda da Escuridão", "autor": "Ursula K. Le Guin", "lancamento": 1969},
    {"id": 22, "titulo": "Snow Crash", "autor": "Neal Stephenson", "lancamento": 1992},
    {"id": 23, "titulo": "Frankenstein", "autor": "Mary Shelley", "lancamento": 1818},
    {"id": 24, "titulo": "Fundação e Império", "autor": "Isaac Asimov", "lancamento": 1952},
    {"id": 25, "titulo": "A Vida, o Universo e Tudo Mais", "autor": "Douglas Adams", "lancamento": 1982},
    {"id": 26, "titulo": "Tropas Estelares", "autor": "Robert A. Heinlein", "lancamento": 1959},
    {"id": 27, "titulo": "Segunda Fundação", "autor": "Isaac Asimov", "lancamento": 1953},
    {"id": 28, "titulo": "Messias de Duna", "autor": "Frank Herbert", "lancamento": 1969},
    {"id": 29, "titulo": "A Guerra Eterna", "autor": "Joe Haldeman", "lancamento": 1974},
    {"id": 30, "titulo": "O Homem do Castelo Alto", "autor": "Philip K. Dick", "lancamento": 1962},
    {"id": 31, "titulo": "O Fim da Infância", "autor": "Arthur C. Clarke", "lancamento": 1953},
    {"id": 32, "titulo": "Encontro com Rama", "autor": "Arthur C. Clarke", "lancamento": 1973},
    {"id": 33, "titulo": "Flores para Algernon", "autor": "Daniel Keyes", "lancamento": 1966},
    {"id": 34, "titulo": "A Lua é uma Amante Dura", "autor": "Robert A. Heinlein", "lancamento": 1966},
    {"id": 35, "titulo": "Xenocídio", "autor": "Orson Scott Card", "lancamento": 1991},
    {"id": 36, "titulo": "Filhos de Duna", "autor": "Frank Herbert", "lancamento": 1976},
    {"id": 37, "titulo": "Os Despossuídos", "autor": "Ursula K. Le Guin", "lancamento": 1974},
    {"id": 38, "titulo": "Anel de Mundo", "autor": "Larry Niven", "lancamento": 1970},
    {"id": 39, "titulo": "A Sombra do Exterminador", "autor": "Orson Scott Card", "lancamento": 1999},
    {"id": 40, "titulo": "Um Cântico para Leibowitz", "autor": "Walter M. Miller Jr.", "lancamento": 1959},
    {"id": 41, "titulo": "As Cavernas de Aço", "autor": "Isaac Asimov", "lancamento": 1954},
    {"id": 42, "titulo": "O Homem Invisível", "autor": "H.G. Wells", "lancamento": 1897},
    {"id": 43, "titulo": "Considere Phlebas", "autor": "Iain M. Banks", "lancamento": 1987},
    {"id": 44, "titulo": "Cama de Gato", "autor": "Kurt Vonnegut", "lancamento": 1963},
    {"id": 45, "titulo": "Vinte Mil Léguas Submarinas", "autor": "Jules Verne", "lancamento": 1870},
    {"id": 46, "titulo": "O Enigma de Andrômeda", "autor": "Michael Crichton", "lancamento": 1969},
    {"id": 47, "titulo": "Contato", "autor": "Carl Sagan", "lancamento": 1985},
    {"id": 48, "titulo": "Marte Vermelho", "autor": "Kim Stanley Robinson", "lancamento": 1992},
    {"id": 49, "titulo": "Limites da Fundação", "autor": "Isaac Asimov", "lancamento": 1982},
    {"id": 50, "titulo": "O Marciano", "autor": "Andy Weir", "lancamento": 2011},
    {"id": 51, "titulo": "Jogador Número 1", "autor": "Ernest Cline", "lancamento": 2011},
    {"id": 52, "titulo": "O Problema dos Três Corpos", "autor": "Liu Cixin", "lancamento": 2008},
    {"id": 53, "titulo": "Devorar", "autor": "Andy Weir", "lancamento": 2021},
    {"id": 54, "titulo": "Sistemas Críticos (Murderbot)", "autor": "Martha Wells", "lancamento": 2017},
    {"id": 55, "titulo": "Leviatã Desperta", "autor": "James S.A. Corey", "lancamento": 2011},
    {"id": 56, "titulo": "Matéria Escura", "autor": "Blake Crouch", "lancamento": 2016},
    {"id": 57, "titulo": "Fúria Vermelha", "autor": "Pierce Brown", "lancamento": 2014},
    {"id": 58, "titulo": "A Longa Viagem a um Pequeno Planeta Hostil", "autor": "Becky Chambers", "lancamento": 2014},
    {"id": 59, "titulo": "A Guerra do Velho", "autor": "John Scalzi", "lancamento": 2005},
    {"id": 60, "titulo": "Aniquilação", "autor": "Jeff VanderMeer", "lancamento": 2014},
    {"id": 61, "titulo": "Justiça Ancilar", "autor": "Ann Leckie", "lancamento": 2013},
    {"id": 62, "titulo": "Filhos do Tempo", "autor": "Adrian Tchaikovsky", "lancamento": 2015},
    {"id": 63, "titulo": "Recursão", "autor": "Blake Crouch", "lancamento": 2019},
    {"id": 64, "titulo": "A Hospedeira", "autor": "Stephenie Meyer", "lancamento": 2008},
    {"id": 65, "titulo": "Redshirts", "autor": "John Scalzi", "lancamento": 2012},
    {"id": 66, "titulo": "Silo", "autor": "Hugh Howey", "lancamento": 2012},
    {"id": 67, "titulo": "Oryx e Crake", "autor": "Margaret Atwood", "lancamento": 2003},
    {"id": 68, "titulo": "Carbono Alterado", "autor": "Richard K. Morgan", "lancamento": 2002},
    {"id": 69, "titulo": "História da Sua Vida e Outros Contos", "autor": "Ted Chiang", "lancamento": 2002},
    {"id": 70, "titulo": "Mar da Tranquilidade", "autor": "Emily St. John Mandel", "lancamento": 2022},
    {"id": 71, "titulo": "Um Salmo para o Selvagem Solitário", "autor": "Becky Chambers", "lancamento": 2021},
    {"id": 72, "titulo": "Binti", "autor": "Nnedi Okorafor", "lancamento": 2015},
    {"id": 73, "titulo": "Seveneves", "autor": "Neal Stephenson", "lancamento": 2015},
    {"id": 74, "titulo": "Skyward", "autor": "Brandon Sanderson", "lancamento": 2018},
    {"id": 75, "titulo": "A Menina Mecânica", "autor": "Paolo Bacigalupi", "lancamento": 2009},
    {"id": 76, "titulo": "Expiração", "autor": "Ted Chiang", "lancamento": 2019},
    {"id": 77, "titulo": "Fenda Espacial", "autor": "Alastair Reynolds", "lancamento": 2000},
    {"id": 78, "titulo": "Nós Somos Legião (Nós Somos Bob)", "autor": "Dennis E. Taylor", "lancamento": 2016},
    {"id": 79, "titulo": "Anathem", "autor": "Neal Stephenson", "lancamento": 2008},
    {"id": 80, "titulo": "Blindsight", "autor": "Peter Watts", "lancamento": 2006},
    {"id": 81, "titulo": "A Estrela de Pandora", "autor": "Peter F. Hamilton", "lancamento": 2004},
    {"id": 82, "titulo": "A Sociedade de Preservação de Kaijus", "autor": "John Scalzi", "lancamento": 2022},
    {"id": 83, "titulo": "Spin", "autor": "Robert Charles Wilson", "lancamento": 2005},
    {"id": 84, "titulo": "A Terra Longa", "autor": "Pratchett & Baxter", "lancamento": 2012},
    {"id": 85, "titulo": "Os Humanos", "autor": "Matt Haig", "lancamento": 2013},
    {"id": 86, "titulo": "Upgrade", "autor": "Blake Crouch", "lancamento": 2022},
    {"id": 87, "titulo": "O Espaço entre Mundos", "autor": "Micaiah Johnson", "lancamento": 2020},
    {"id": 88, "titulo": "Presa", "autor": "Michael Crichton", "lancamento": 2002},
    {"id": 89, "titulo": "Embassytown", "autor": "China Miéville", "lancamento": 2011},
    {"id": 90, "titulo": "O Gambito da Raposa", "autor": "Yoon Ha Lee", "lancamento": 2016},
    {"id": 91, "titulo": "Borne", "autor": "Jeff VanderMeer", "lancamento": 2017},
    {"id": 92, "titulo": "Robopocalypse", "autor": "Daniel H. Wilson", "lancamento": 2011},
    {"id": 93, "titulo": "O Ladrão Quântico", "autor": "Hannu Rajaniemi", "lancamento": 2010},
    {"id": 94, "titulo": "Ilium", "autor": "Dan Simmons", "lancamento": 2003},
    {"id": 95, "titulo": "Solaris", "autor": "Stanislaw Lem", "lancamento": 1961},
    {"id": 96, "titulo": "A Estrada", "autor": "Cormac McCarthy", "lancamento": 2006},
    {"id": 97, "titulo": "O Fim da Eternidade", "autor": "Isaac Asimov", "lancamento": 1955},
    {"id": 98, "titulo": "O Planeta dos Macacos", "autor": "Pierre Boulle", "lancamento": 1963},
    {"id": 99, "titulo": "Starfish", "autor": "Peter Watts", "lancamento": 1999},
    {"id": 100, "titulo": "Laranja Mecânica", "autor": "Anthony Burgess", "lancamento": 1962}
]

@app.route('/livros', methods=['GET'])
def obter_livros():
    return jsonify(livros_sci_fi)


@app.route('/livros/<int:id>', methods=['GET'])
def obter_livros_por_id(id):
    for livro in livros_sci_fi:
        if livro.get('id')== id:
            return jsonify(livro)
        
@app.route('/livros/titulo/<string:titulo>', methods=['GET'])
def obter_livros_por_titulo(titulo):
    resultado= []
    for livro in livros_sci_fi:
        if titulo.lower() in livro.get('titulo').lower():
            resultado.append(livro)
    if resultado:
        return jsonify(resultado)
    return jsonify({"mensagem": "Livro não encontrado"}), 404

app.run(port=5000, host="localhost", debug=True)