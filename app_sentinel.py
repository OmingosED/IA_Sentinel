# IA Sentinel - Analisador de clima organizacional 
# TextBlob - PNL

#Importar bibliotecas
import streamlit as st
from textblob import TextBlob
from deep_translator import GoogleTranslator as Translator


#iniciaizar o tradutor
translator = Translator(source='auto', target='en')


#configurar o visual
st.set_page_config(page_title="IA Sentinel", page_icon=":robot:", layout="centered")

st.title("IA Sentinel Pro- Analisador Multilíngue de Clima Organizacional")
st.write("bem vindo ao IA Sentinel, a ferramenta de análise de clima organizacional baseada em inteligência artificial. Esta aplicação utiliza a biblioteca TextBlob para realizar análises de sentimento e classificação lógica dos dados fornecidos pelos usuários.")

#entrada de dados
placeholder = "Exemplo: O atendimento é excelente, mas o banheiro é uma bosta."
feedback_pt = st.text_area("Insira seu feedback sobre o clima organizacional:", placeholder=placeholder)

# Classificação lógica
if st.button("Analisar"):
    if feedback_pt:
        try:
            #1. Tradução (TextBlob tem suporte melhor para análise em inglês)
            feedback_en = translator.translate(feedback_pt)

            # Lógica de IA (PNL) sobre o texto traduzido
            bob = TextBlob(feedback_en)
            
            polaridade = bob.sentiment.polarity # vai de -1 a 1, onde -1 é negativo, 0 é neutro e 1 é positivo


            # Exibição dos resultados
            st.divider()
            column1, column2 = st.columns(2)
            with column1:
                st.write("** Texto traduzido para inglês:**")
                st.caption(feedback_en)

            with column2:
                st.write("** Análise de Sentimento:**")

            if polaridade > 0.1:
                st.success(f"Sentimento : Positivo (Score: {polaridade:.2f})")
                st.balloons() #efeito visual legal
            elif polaridade < -0.1:
                st.error(f"Sentimento : Negativo (Score: {polaridade:.2f})")
            else:
                st.warning(f"Sentimento : Neutro (Score: {polaridade:.2f})")

            # resultados - explicação técnica
            with st.expander("Ver Metadados da analise"):
                st.write("Texto original enviado para tradução automática.")
                st.write(f"Polaridade: {polaridade:.2f}")
                st.write(f"Subjetividade: {bob.sentiment.subjectivity:.2f}")
                st.write("A subjetividade indica o grau de opinião ou sentimento presente no texto, variando de 0 (objetivo) a 1 (subjetivo).")
        except Exception as e:
            st.error(f"Ocorreu um erro na tradução: {e}. Tente novamente.")
    else:
        st.warning("Por favor, insira seu feedback antes de analisar.")

st.sidebar.info("""
**conceitos usados:**
        - **TextBlob**: Biblioteca de processamento de linguagem natural (PNL) para análise de sentimento e classificação lógica.
        - **Googletrans**: Biblioteca para tradução de texto, permitindo a análise de feedbacks em múltiplos idiomas.
        - **subjetividade**: Indica o grau de opinião ou sentimento presente no texto, variando de 0 (objetivo) a 1 (subjetivo).
        - **polaridade**: Indica o sentimento geral do texto, variando de -1 (negativo) a 1 (positivo).
        """) 