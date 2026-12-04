define n = Character("Narrador")
define e = Character("Zap", color="#bb0000")
define s = Character("Sofia")
define l = Character("Lucas")
define m = Character("Maya")
define p = Character("[prota]")

default prota = "Ronaldo"
default js = False
default jl = False
default jm = False
default carinho = 0
default chave = False

label start:
    scene bg room
    n "ENALJACK: A FESTA DO PIJAMA"
    menu:
        "Ronaldo":
            $ prota = "Ronaldo"
        "Joelma":
            $ prota = "Joelma"
        "Bolsonario":
            $ prota = "Bolsonario"
    n "[prota] está organizando uma festa do pijama."
    n "Seus pais estão em uma importantíssima viagem de negócios."
    s "Finalmente! Estava esperando por essa noite!"
    l "Trouxe meu videogame e alguns lanches."
    m "Eu trouxe meus materiais de desenho."
    p "Parece que temos tudo!"

label jogos:
    menu:
        "Jogar com Sofia" if not js:
            $ js = True
            s "Vamos jogar meu jogo de ritmo!"
            n "Vocês passam vários minutos jogando."
            s "Eu adoro música. É uma das poucas coisas que me deixam feliz."
            p "Você é muito boa nisso!"
            s "Obrigada! Agora quero ver você tentar!"
            jump jogos
        "Jogar com Lucas" if not jl:
            $ jl = True
            l "Meu jogo é de aventura!"
            n "Vocês exploram cavernas e enfrentam monstros."
            l "Meu sonho é conhecer lugares assim."
            p "Você gosta de explorar?"
            l "Sim. Quero viajar pelo mundo algum dia."
            jump jogos
        "Jogar com Maya" if not jm:
            $ jm = True
            m "Meu jogo é de investigação."
            n "Vocês procuram pistas e resolvem um mistério."
            m "Adoro histórias misteriosas."
            p "Você gosta de mistérios?"
            m "Gosto. Principalmente quando ninguém percebe os detalhes."
            jump jogos
    jump discussao

label discussao:
    s "Meu jogo foi o melhor!"
    l "O meu tinha muito mais ação!"
    m "Vocês estão esquecendo o meu!"
    p "Calma, gente!"
    menu:
        "O jogo da Sofia":
            s "EU SABIA!"
            l "Que injustiça!"
        "O jogo do Lucas":
            l "Finalmente alguém sensato!"
            s "Ah, qual é?"
        "O jogo da Maya":
            m "Obrigada! Sabia que você tinha bom gosto."
            s "Não acredito!"
        "Todos foram ótimos":
            s "Resposta diplomática."
            l "Pelo menos ninguém brigou."
            m "Eu gostei de todos também."
    jump hobby

label hobby:
    n "Depois dos jogos, vocês decidem fazer alguma atividade."
    menu:
        "Pescar com Lucas":
            l "Meu pai me ensinou a pescar."
            p "Você sente saudade dele?"
            l "Sim. Ele viajava muito quando eu era pequeno."
            l "Por isso gosto de passar tempo com meus amigos."
            p "Acho que entendo."
            l "Obrigado por me ouvir."
        "Cantar com Sofia":
            s "Eu canto quando estou triste."
            p "Você gostaria de ser cantora?"
            s "Sim, mas tenho medo de ser julgada."
            p "Não deveria ter vergonha."
            s "Obrigada. Você é um bom amigo."
        "Desenhar com Maya":
            m "Quer desenhar comigo?"
            p "Claro!"
            m "Às vezes desenho coisas que não consigo falar."
            p "Seus desenhos são incríveis."
            m "Você realmente acha?"
            p "Acho. Nunca deixe de desenhar."
            m "Obrigada... isso significa muito."
            $ carinho += 1
    jump televisao

label televisao:
    n "Mais tarde, todos vão assistir televisão."
    s "Vamos assistir uma comédia!"
    l "Desde que não seja muito chata."
    m "Posso sentar aqui perto de você?"
    menu:
        "Sentar com Maya":
            p "Claro, pode ficar aqui."
            m "Gosto de conversar com você."
            $ carinho += 1
        "Sentar com Sofia":
            s "Vamos dividir a pipoca!"
        "Sentar com Lucas":
            l "Vamos assistir ao filme juntos!"
    n "O filme continua por alguns minutos."
    if carinho >= 2:
        n "Maya olha discretamente para uma estante."
        n "Ela caminha na sua direção, mas esbarra na prateleira."
        n "Uma pequena chave cai no chão."
        m "Ai! Minha cabeça..."
        p "Você está bem?"
        m "Estou... não foi nada."
        n "Você percebe uma chave estranha no chão."
        menu:
            "Pegar a chave":
                $ chave = True
                n "Você guarda a chave discretamente."
            "Deixar a chave":
                n "Você deixa a chave onde está."
    n "De repente, alguém bate à porta."
    play sound "audio/knock.mp3"
    n "TOC! TOC! TOC!"
    s "Quem será a essa hora?"
    jump chegada

label chegada:
    e "Boa noite! Meu nome é Zap."
    p "Olá. O que deseja?"
    e "Desculpe incomodar. Sou engenheiro."
    e "Fui demitido recentemente e estou procurando um lugar para ficar."
    e "Minha situação financeira está complicada."
    s "Nossa... que situação difícil."
    e "Não quero causar problemas. Só preciso de um lugar para dormir."
    menu:
        "Perguntar onde ele trabalhava":
            p "Qual era o nome da empresa?"
            e "Uma construtora da região."
            p "E por que foi demitido?"
            e "Cortes de funcionários. Acontece."
            l "Entendi..."
            e "Vocês parecem desconfiar muito de mim."
            jump pedido
        "Permitir que entre":
            jump entrada
        "Recusar":
            jump secreto

label pedido:
    e "Por favor, não tenho para onde ir."
    e "Prometo que não vou incomodar."
    menu:
        "Permitir que entre":
            jump entrada
        "Recusar":
            jump secreto

label entrada:
    n "Zap entra na sala e agradece."
    e "Que casa agradável."
    e "Vocês parecem uma família muito unida."
    m "Somos apenas amigos."
    e "Entendo. E onde fica o banheiro?"
    p "No corredor."
    e "E aquele outro corredor?"
    p "Por quê?"
    e "Curiosidade. Sou engenheiro, gosto de observar construções."
    n "Zap continua fazendo perguntas sobre a casa."
    e "Talvez alguém pudesse me mostrar o porão."
    e "Ou talvez eu pudesse conversar um pouco com algum de vocês."
    menu:
        "Deixar Zap conhecer o porão":
            jump gameover
        "Deixar Zap sozinho com Sofia":
            jump gameover
        "Deixar Zap sozinho com Lucas":
            jump gameover
        "Deixar Zap sozinho com Maya":
            jump gameover
        "Continuar todos juntos":
            jump final_noite

label final_noite:
    n "A conversa continua, mas Zap parece cada vez mais insistente."
    e "Será que você poderia conversar comigo a sós?"
    e "Só alguns minutos. Tenho algo importante para contar."
    menu:
        "Ficar sozinho com Zap":
            jump revelacao
        "Recusar e chamar ajuda":
            jump bom

label revelacao:
    scene black
    e "Finalmente... só nós dois."
    p "O que está acontecendo?"
    e "Zap nunca existiu."
    e "Meu verdadeiro nome é ENALJACK."
    n "Você percebe que está em perigo."
    e "Venha comigo. Quero mostrar uma coisa no porão."
    p "Não vou a lugar nenhum com você!"
    n "Você corre pelo corredor."
    jump sobrevivencia

label sobrevivencia:
    n "Você chega ao porão e escuta passos."
    e "EU SEI QUE VOCÊ ESTÁ AÍ!"
    menu:
        "Esconder-se nas caixas":
            n "Você se esconde entre algumas caixas."
            e "Onde você está?"
            n "Enaljack passa perto de você."
            jump descoberta
        "Tentar enfrentar Enaljack":
            jump gameover

label descoberta:
    n "Você encontra uma porta trancada."
    n "Do outro lado, alguém pede ajuda."
    if chave:
        menu:
            "Usar a chave suspeita":
                n "A chave abre a porta."
                jump laboratorio
            "Ignorar a porta":
                jump fuga
    else:
        n "Você não tem como abrir a porta."
        jump fuga

label laboratorio:
    n "Uma pessoa está presa no porão."
    "Desconhecido" "Você conseguiu me encontrar..."
    p "Quem é você?"
    "Desconhecido" "Não temos tempo. Preciso mostrar uma coisa."
    n "A pessoa aponta para uma passagem escondida."
    "Desconhecido" "Existe um laboratório debaixo desta casa."
    scene black
    n "FINAL VERDADEIRO: A ORIGEM."
    "Desconhecido" "Venha comigo. Você precisa conhecer a verdade."
    n "CONTINUA..."
    return

label fuga:
    n "Você encontra uma saída e consegue escapar."
    scene black
    n "FINAL ALTERNATIVO: SOBREVIVENTE."
    e "VOCÊ PODE TER ESCAPADO, MAS AINDA NÃO ACABOU."
    return

label secreto:
    p "Desculpe, não podemos deixar você entrar."
    e "Tudo bem. Entendo perfeitamente."
    n "Zap vai embora tranquilamente."
    scene black
    n "FINAL SECRETO: A PORTA FECHADA."
    e "Interessante... você não é tão ingênuo quanto pensei."
    return

label gameover:
    scene black
    n "De repente, você sente cheiro de sangue."
    play sound "audio/gunshot.mp3"
    n "GAME OVER."
    e "VOCÊ DEVERIA TER ME ESCUTADO."
    return

label bom:
    scene black
    n "Todos chamam ajuda e permanecem juntos."
    n "Zap percebe que foi descoberto e foge."
    s "Ainda bem que estamos todos bem!"
    l "Essa festa ficou muito estranha."
    m "Pelo menos ninguém se machucou."
    n "FINAL BOM: A FESTA SOBREVIVEU."
    e "VOCÊS NÃO SABEM O QUE ACABARAM DE EVITAR."
    return