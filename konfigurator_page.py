import streamlit as st
import pandas as pd
import plotly.graph_objects as go


def render_konfigurator():
    """Renderuje sekci Konfigurátor s návštěvností konfigurátoru."""
    
    st.write("# 📊 Návštěvnost konfigurátoru")
    
    # ── Sidebar – Vstupní data pro měsíce (pouze v Konfigurátor sekci) ────────
    
    st.sidebar.subheader("📅 Zadej návštěvnost po měsících")
    
    months = ["Leden", "Únor", "Březen", "Duben", "Květen", "Červen", 
              "Červenec", "Srpen", "Září", "Říjen", "Listopad", "Prosinec"]
    
    # Výchozí hodnoty
    default_values = [299, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    
    # Vstupní pole pro každý měsíc
    monthly_data = {}
    for i, month in enumerate(months):
        monthly_data[month] = st.sidebar.number_input(
            f"{month}",
            min_value=0,
            value=default_values[i],
            step=1
        )
    
    # ── Výpočty ──────────────────────────────────────────────────────────────────
    
    # Q1: Leden, Únor, Březen
    q1 = monthly_data["Leden"] + monthly_data["Únor"] + monthly_data["Březen"]
    
    # Q2: Duben, Květen, Červen
    q2 = monthly_data["Duben"] + monthly_data["Květen"] + monthly_data["Červen"]
    
    # Q3: Červenec, Srpen, Září
    q3 = monthly_data["Červenec"] + monthly_data["Srpen"] + monthly_data["Září"]
    
    # Q4: Říjen, Listopad, Prosinec
    q4 = monthly_data["Říjen"] + monthly_data["Listopad"] + monthly_data["Prosinec"]
    
    # Celkový součet
    total = q1 + q2 + q3 + q4
    
    # ── Metriky – Velké karty s barvami kvartálů ────────────────────────────────
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            label="Q1 (Led-Bře)",
            value=f"{q1:,}"
        )
        st.markdown("""
        <div style="background-color: #87CEEB; padding: 8px; border-radius: 6px; text-align: center; margin-top: -10px;">
            <span style="color: #000000; font-weight: bold; font-size: 0.85rem;">1. čtvrtletí (Q1)</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.metric(
            label="Q2 (Dub-Čer)",
            value=f"{q2:,}"
        )
        st.markdown("""
        <div style="background-color: #FFB6C1; padding: 8px; border-radius: 6px; text-align: center; margin-top: -10px;">
            <span style="color: #000000; font-weight: bold; font-size: 0.85rem;">2. čtvrtletí (Q2)</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.metric(
            label="Q3 (Čvc-Zář)",
            value=f"{q3:,}"
        )
        st.markdown("""
        <div style="background-color: #90EE90; padding: 8px; border-radius: 6px; text-align: center; margin-top: -10px;">
            <span style="color: #000000; font-weight: bold; font-size: 0.85rem;">3. čtvrtletí (Q3)</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.metric(
            label="Q4 (Říj-Pro)",
            value=f"{q4:,}"
        )
        st.markdown("""
        <div style="background-color: #FFFFE0; padding: 8px; border-radius: 6px; text-align: center; margin-top: -10px;">
            <span style="color: #000000; font-weight: bold; font-size: 0.85rem;">4. čtvrtletí (Q4)</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.metric(
            label="🎯 Návštěvnost celkem",
            value=f"{total:,}"
        )
        st.markdown("""
        <div style="background-color: #FFE4E1; padding: 8px; border-radius: 6px; text-align: center; margin-top: -10px;">
            <span style="color: #000000; font-weight: bold; font-size: 0.85rem;">Návštěvnost celkem</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    # ── Info box – Žlutý panel (centrovaný) ──────────────────────────────────────
    
    st.markdown("""
    <div class="info-box">
        <p><strong>💡 Tip:</strong> Upravuj čísla v levém panelu a dashboard se automaticky přepočítá. Všechny metriky a grafy se aktualizují v reálném čase.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    # ── Tabulka s měsíčními daty ─────────────────────────────────────────────────
    
    st.subheader("📋 Měsíční přehled")
    
    # Přepínač mezi tabulkou a grafem
    tab1, tab2 = st.tabs(["📊 Tabulka", "📈 Graf"])
    
    with tab1:
        data = {
            "Měsíc": months,
            "Počet návštěv": [monthly_data[month] for month in months]
        }
        
        df = pd.DataFrame(data)
        df.index = range(1, len(df) + 1)
        
        st.dataframe(df, use_container_width=True)
    
    with tab2:
        # Vytvoř barevný graf podle kvartálů
        colors = []
        for month in months:
            if month in ["Leden", "Únor", "Březen"]:
                colors.append("#87CEEB")  # Q1 - Světle modrá
            elif month in ["Duben", "Květen", "Červen"]:
                colors.append("#FFB6C1")  # Q2 - Oranžovo-růžová
            elif month in ["Červenec", "Srpen", "Září"]:
                colors.append("#90EE90")  # Q3 - Zelená
            else:
                colors.append("#FFFFE0")  # Q4 - Žlutá
        
        fig = go.Figure(data=[
            go.Bar(
                x=months,
                y=[monthly_data[month] for month in months],
                marker=dict(color=colors),
                text=[monthly_data[month] for month in months],
                textposition="auto",
            )
        ])
        
        fig.update_layout(
            title="Měsíční návštěvnost",
            xaxis_title="Měsíc",
            yaxis_title="Počet návštěv",
            height=400,
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            font=dict(color="#31333F", size=12),
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="#EEEEEE"),
            margin=dict(l=50, r=50, t=50, b=50)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # ── Tabulka s kvartály ───────────────────────────────────────────────────────
    
    st.subheader("📊 Kvartální přehled")
    
    # Přepínač mezi tabulkou a grafem
    tab3, tab4 = st.tabs(["📊 Tabulka", "📈 Graf"])
    
    with tab3:
        quarterly_data = {
            "Kvartál": ["Q1 (Led-Bře)", "Q2 (Dub-Čer)", "Q3 (Čvc-Zář)", "Q4 (Říj-Pro)", "Celkem"],
            "Počet návštěv": [q1, q2, q3, q4, total]
        }
        
        df_quarterly = pd.DataFrame(quarterly_data)
        df_quarterly.index = range(1, len(df_quarterly) + 1)
        
        st.dataframe(df_quarterly, use_container_width=True)
    
    with tab4:
        quarterly_colors = ["#87CEEB", "#FFB6C1", "#90EE90", "#FFFFE0"]
        quarterly_labels = ["Q1 (Led-Bře)", "Q2 (Dub-Čer)", "Q3 (Čvc-Zář)", "Q4 (Říj-Pro)"]
        quarterly_values = [q1, q2, q3, q4]
        
        fig_quarterly = go.Figure(data=[
            go.Bar(
                x=quarterly_labels,
                y=quarterly_values,
                marker=dict(color=quarterly_colors),
                text=quarterly_values,
                textposition="auto",
            )
        ])
        
        fig_quarterly.update_layout(
            title="Kvartální návštěvnost",
            xaxis_title="Kvartál",
            yaxis_title="Počet návštěv",
            height=400,
            plot_bgcolor="#FFFFFF",
            paper_bgcolor="#FFFFFF",
            font=dict(color="#31333F", size=12),
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor="#EEEEEE"),
            margin=dict(l=50, r=50, t=50, b=50)
        )
        
        st.plotly_chart(fig_quarterly, use_container_width=True)
