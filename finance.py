def calcular_lucro(preco_venda, taxa_plataforma, custo_produto):
    valor_recebido = preco_venda - taxa_plataforma
    lucro_liquido = valor_recebido - custo_produto
    anuncio = lucro_liquido * 0.30
    pro_labore = lucro_liquido - anuncio

    return {
        "valor_recebido": valor_recebido,
        "lucro_liquido": lucro_liquido,
        "anuncio": anuncio,
        "pro_labore": pro_labore
    }