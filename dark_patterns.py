DARK_PATTERNS = {
    # acusação direta de engano / manipulação
    "estelionato": 10, "propaganda enganosa": 10, "publicidade enganosa": 10,
    "promocao enganosa": 10, "golpe": 9, "fraude": 9, "enganoso": 9,
    "enganacao": 9, "manipulacao": 9, "manipulativo": 9, "armadilha": 9,
    "ma fe": 9, "enganar": 8, "enganado": 8, "engano": 8, "manipular": 8,
    "pegadinha": 8, "picaretagem": 8, "abusivo": 8, "induz": 8, "induzir": 8,
    "induzindo": 8, "gatilho mental": 8, "se aproveita": 7, "mentira": 7,
    "mentiroso": 7, "falso": 7, "falsa": 7, "roubo": 6, "roubado": 6,
    "fake": 6, "abuso": 6, "aproveitamento": 5, "ladrao": 5,

    # custos ocultos / drip pricing
    "taxa escondida": 10, "taxa oculta": 10, "valor escondido": 9,
    "cobranca indevida": 9, "cobranca extra": 8, "cobrado a mais": 8,
    "so aparece no final": 8, "sem avisar": 7, "sem transparencia": 7,
    "letra miudinha": 7, "letras miudas": 7, "letra pequena": 6,
    "sem aviso": 6, "so descobri": 6, "nao informa": 5, "surpresa": 4,
    "acrescimo": 4, "preco final": 4, "taxa de servico": 4, "taxa": 2,
    "taxas": 2, "frete gratis": 3,

    # preço diferente / inflado
    "mais caro no app": 8, "preco inflado": 8, "preco no balcao": 7,
    "preco diferente": 7, "valor diferente": 6, "preco do cardapio": 5,
    "aumentou o preco": 5,

    # assinatura / retenção / dificuldade de saída
    "renovacao automatica": 9, "nao consigo cancelar": 9,
    "impossivel cancelar": 9, "dificil cancelar": 8, "debito automatico": 6,
    "cobrado depois": 6, "teste gratis": 5, "periodo gratis": 4,
    "gratis ate": 4, "renovacao": 4, "cancelamento": 4, "assinatura": 3,
    "clube": 3, "cancelar": 3, "cartao cadastrado": 3,

    # consentimento / ação sem autorização
    "sem autorizacao": 8, "sem autorizar": 8, "nao autorizei": 8,
    "sem eu pedir": 8, "sem eu querer": 8, "sem permissao": 7,
    "cliquei sem querer": 7, "sem querer cliquei": 7, "sem perceber": 6,
    "sem notar": 5, "sem querer": 5,

    # pré-seleção / sneak into basket / interface confusa
    "adicionou sozinho": 9, "adiciona sozinho": 9, "adicionado automaticamente": 9,
    "ja vem marcado": 9, "vem marcado": 8, "pre marcado": 8,
    "marcado por padrao": 8, "botao escondido": 7, "interface confusa": 6,
    "opcao escondida": 6, "escondido": 6, "escondem": 6, "botao pequeno": 5,
    "dificil de achar": 5, "confuso": 4, "confusao": 4, "item adicional": 4,
    "doacao": 3, "gorjeta": 3, "seguro": 3, "brinde": 2,

    # urgência / escassez / persuasão / hábito
    "cronometro": 6, "contagem regressiva": 6, "urgencia": 6, "escassez": 6,
    "pressionar": 6, "nudge": 6, "persuasao": 6, "persuasivo": 6,
    "vicio": 6, "viciante": 6, "compulsivo": 6, "pressao": 5, "gatilho": 5,
    "impulso": 5, "oferta relampago": 5, "so hoje": 5, "ultimas unidades": 5,
    "insistente": 5, "insistem": 5, "acabando": 4, "toda hora": 4, "spam": 4,
    "incentiva": 4, "notificacao": 3, "notificacoes": 3, "estimula": 3,

    # cupom / desconto / promoção
    "desconto falso": 9, "promocao falsa": 9, "oferta falsa": 9,
    "cupom sumiu": 8, "cupom invalido": 7, "desconto sumiu": 7,
    "cupom nao funciona": 6, "desconto nao": 4, "cupom": 2, "promocao": 2,

    # publicidade / ranking pago
    "pago para aparecer": 8, "restaurante pago": 6, "aparece primeiro": 5,
    "patrocinado": 4, "anuncio": 3, "propaganda": 3, "publicidade": 3,
    "destaque": 2,

    # suporte / estorno / reação do usuário
    "nao consigo falar": 7, "nao devolveram": 7, "nao devolve": 7,
    "nao estornam": 7, "nao reembolsam": 7, "procon": 7, "ninguem resolve": 6,
    "sem atendimento": 6, "reclame aqui": 6, "descaso": 5, "desrespeito": 5,
    "processar": 5, "denuncia": 5, "chatbot": 4, "robo": 3, "atendente": 3,
    "estorno": 3, "reembolso": 3, "suporte": 2,

    # públicos vulneráveis (contexto)
    "menor de idade": 5, "idoso": 5, "idosa": 5, "idosos": 5,
    "terceira idade": 5, "vulneravel": 5, "crianca": 4, "criancas": 4,
    "adolescente": 4, "aposentado": 4, "sem entender": 4, "acessibilidade": 4,
    "deficiencia": 4, "leitor de tela": 4, "minha avo": 3, "vovo": 3,
    "nao entendeu": 3, "meu filho": 2, "minha filha": 2,

    # privacidade / dados
    "lgpd": 5, "rastreia": 5, "privacidade": 4, "dados pessoais": 3
}