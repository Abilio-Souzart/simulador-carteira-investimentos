"""
Sidebar de navegação da aplicação.

A navegação é funcional: cada etapa já visitada vira um botão clicável que
leva você de volta a ela. Etapas futuras ficam bloqueadas até serem
alcançadas na ordem natural do fluxo (inicio -> quiz -> perfil -> ativos ->
alocacao -> projecao).
"""

import streamlit as st

ETAPAS_NAV = ["inicio", "quiz", "perfil", "ativos", "alocacao", "projecao"]
NOMES_NAV = ["Início", "Quiz", "Perfil", "Ativos", "Alocação", "Projeção"]


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown("### Simulador de Carteira")
        st.markdown("---")
        st.markdown("**Etapas**")

        etapa_atual = st.session_state.etapa
        idx_atual = ETAPAS_NAV.index(etapa_atual)

        for et, nm in zip(ETAPAS_NAV, NOMES_NAV):
            idx_este = ETAPAS_NAV.index(et)
            if idx_este == idx_atual:
                st.button(f"{nm} (etapa atual)", key=f"nav_{et}", use_container_width=True,
                          disabled=True, type="secondary")
            elif idx_este < idx_atual:
                if st.button(f"{nm} — concluída", key=f"nav_{et}", use_container_width=True):
                    st.session_state.etapa = et
                    st.rerun()
            else:
                st.button(nm, key=f"nav_{et}", use_container_width=True, disabled=True)

        st.markdown("---")

        # Resumo
        if st.session_state.get("perfil"):
            st.markdown("**Seu perfil**")
            st.markdown(
                f'<div style="background:#F9FAFB;border-left:3px solid #D1D5DB;'
                f'border-radius:8px;padding:10px 14px;margin-bottom:10px;">'
                f'<span style="color:#111827;font-weight:600;">{st.session_state.perfil}</span>'
                f'</div>', unsafe_allow_html=True)

        sel = st.session_state.get("ativos_selecionados", [])
        if sel:
            st.caption(f"{len(sel)} ativo(s) selecionado(s)")

        pesos = st.session_state.get("pesos", {})
        if pesos:
            st.caption(f"Total alocado: {sum(pesos.values()):.0f}%")

        st.markdown("---")
        if st.session_state.etapa != "inicio":
            if st.button("Recomeçar simulação", use_container_width=True):
                for k in list(st.session_state.keys()):
                    del st.session_state[k]
                st.rerun()

        st.caption("Ferramenta educacional — não é recomendação de investimento.")
