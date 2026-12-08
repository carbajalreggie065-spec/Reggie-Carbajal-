import streamlit as st
from tutor import Tutor, LocalModel, MODES, MODEL
st.set_page_config(page_title='Python AI Tutor', page_icon='🐍')
st.title('Python AI Tutor')
st.caption('Learn Python step by step | ' + MODEL)
@st.cache_resource
def load_model():
    return LocalModel()
if 'tutor' not in st.session_state:
    with st.spinner('Loading the language model (first run downloads weights)...'):
        st.session_state.tutor = Tutor(load_model())
    st.session_state.log = []
tutor = st.session_state.tutor
mode = st.sidebar.selectbox('Tutoring mode', ['auto', *MODES])
if st.sidebar.button('Reset conversation'):
    tutor.reset(); st.session_state.log = []
with st.sidebar.expander('Tokenization demonstration'):
    sample = st.text_input('Text', 'print("Hello")')
    tokens, ids = tutor.backend.tokenize(sample)
    st.write(tokens); st.write(ids); st.write('Tokens:', len(ids))
for role, content, stats in st.session_state.log:
    with st.chat_message(role):
        st.markdown(content)
        if stats: st.caption(stats)
if question := st.chat_input('Ask a Python question or paste code'):
    try:
        with st.spinner('Generating feedback...'):
            result = tutor.ask(question, mode)
        stats = f'{result.mode} | {result.input_tokens} input / {result.output_tokens} output tokens | {result.seconds:.2f}s'
        st.session_state.log.extend([('user', question, ''), ('assistant', result.answer, stats)])
        st.rerun()
    except Exception as e:
        st.error(str(e))
st.sidebar.caption('Model feedback may be incorrect. Student code is never executed.')
