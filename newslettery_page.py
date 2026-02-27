import streamlit as st
import pandas as pd
from datetime import datetime


def render_newslettery():
    """Renderuje sekci Newslettery s kompletní evidencí newsletterů."""

    st.markdown("""
        <style>
        /* Kompaktní layout */
        .block-container {
            padding-top: 0.8rem !important;
            padding-bottom: 0.8rem !important;
        }
        /* Nenápadný křížek */
        div[data-testid="stButton"] button {
            min-height: 0px !important;
        }
        </style>
    """, unsafe_allow_html=True)

    st.write("# 📧 Newslettery")

    if "newsletters" not in st.session_state:
        st.session_state.newsletters = []

    # ── Sidebar – Formulář ─────────────────────────────────────────────────────

    st.sidebar.subheader("➕ Přidat nový newsletter")

    with st.sidebar.form("newsletter_form", clear_on_submit=True):

        # Datum – vlastní řádek, plná šířka
        datum = st.date_input(
            "Datum",
            value=datetime.now(),
            format="DD.MM.YYYY",
            label_visibility="visible"
        )

        # Název – vlastní řádek pod datem, plná šířka
        název = st.text_input(
            "Název newsletteru",
            label_visibility="visible"
        )

        cílová_skupina = st.selectbox(
            "Cílová skupina",
            ["Obchodní partneři", "Koncový zákazník", "Nový koncový zákazník"],
            label_visibility="visible"
        )

        divize = st.selectbox(
            "Divize",
            ["Nábytek", "Haly", "SySEL"],
            label_visibility="visible"
        )

        odeslaných = st.number_input(
            "Odesláno", min_value=0, step=1,
            label_visibility="visible"
        )
        doručených = st.number_input(
            "Doručeno", min_value=0, step=1,
            label_visibility="visible"
        )
        odhlášení_input = st.number_input(
            "Odhlášení", min_value=0, step=1,
            label_visibility="visible"
        )
        otevření = st.number_input(
            "Otevření (Q)", min_value=0, step=1,
            label_visibility="visible"
        )
        opakované = st.number_input(
            "Opakované (T)", min_value=0, step=1,
            label_visibility="visible"
        )
        prokliky = st.number_input(
            "Prokliky (W)", min_value=0, step=1,
            label_visibility="visible"
        )

        submit_button = st.form_submit_button("✅ Přidat newsletter")

        if submit_button:
            if název:
                ctr = (prokliky / odeslaných * 100) if odeslaných > 0 else 0
                op = ((otevření + opakované) / odeslaných * 100) if odeslaných > 0 else 0

                st.session_state.newsletters.append({
                    "Datum": datum,
                    "Název": název,
                    "Divize": divize,
                    "Cílová skupina": cílová_skupina,
                    "Odesláno": odeslaných,
                    "Doručeno": doručených,
                    "Otevření (Q)": otevření,
                    "Opakované (T)": opakované,
                    "Prokliky (W)": prokliky,
                    "Odhlášení": odhlášení_input,
                    "CTR %": ctr,
                    "OP %": op
                })
                st.sidebar.success("✅ Newsletter přidán!")
                st.rerun()
            else:
                st.sidebar.error("❌ Vyplň název newsletteru!")

    st.sidebar.divider()

    # ── Záložky ────────────────────────────────────────────────────────────────

    newsletter_tabs = st.tabs(["Nábytek", "Haly", "SySEL", "Celkový souhrn"])

    # ── Pomocná funkce pro vykreslení tabulky s mazáním ───────────────────────

    def render_tabulka(group_newsletters, divize_name, cílová_skupina):
        """Vykreslí čistou tabulku pomocí st.dataframe + křížek pro mazání."""

        # Sestavení DataFrame pro zobrazení
        display_rows = []
        for n in group_newsletters:
            datum_val = (n["Datum"].strftime("%d.%m.%Y")
                         if hasattr(n["Datum"], "strftime")
                         else str(n["Datum"]))
            ctr_val = f"{n['CTR %']:.2f} %" if isinstance(n['CTR %'], float) else n['CTR %']
            op_val = f"{n['OP %']:.2f} %" if isinstance(n['OP %'], float) else n['OP %']
            display_rows.append({
                "Datum": datum_val,
                "Název": n["Název"],
                "Odesláno": n["Odesláno"],
                "Doručeno": n["Doručeno"],
                "Otevření (Q)": n["Otevření (Q)"],
                "Opakované (T)": n["Opakované (T)"],
                "Prokliky (W)": n["Prokliky (W)"],
                "Odhlášení": n["Odhlášení"],
                "CTR %": ctr_val,
                "OP %": op_val,
            })

        df = pd.DataFrame(display_rows)
        st.dataframe(df, use_container_width=True, hide_index=True)

        # Křížky pro mazání – pod tabulkou, každý řádek má svůj ✖
        st.markdown(
            "<p style='font-size:11px; color:#aaaaaa; margin:4px 0 2px 0;'>Smazat řádek:</p>",
            unsafe_allow_html=True
        )
        del_cols = st.columns(len(group_newsletters))
        for idx, (col, newsletter) in enumerate(zip(del_cols, group_newsletters)):
            with col:
                actual_idx = None
                for i, n in enumerate(st.session_state.newsletters):
                    if (n["Datum"] == newsletter["Datum"]
                            and n["Název"] == newsletter["Název"]
                            and n["Divize"] == newsletter["Divize"]
                            and n["Cílová skupina"] == newsletter["Cílová skupina"]):
                        actual_idx = i
                        break
                if actual_idx is not None:
                    if st.button(
                        f"✖ {newsletter['Název'][:15]}",
                        key=f"del_{divize_name}_{cílová_skupina}_{idx}",
                        help=f"Smazat: {newsletter['Název']}"
                    ):
                        st.session_state.newsletters.pop(actual_idx)
                        st.rerun()

    # ── Funkce pro záložku divize ──────────────────────────────────────────────

    def render_divize_tab(divize_name):
        divize_newsletters = [n for n in st.session_state.newsletters if n["Divize"] == divize_name]

        if not divize_newsletters:
            st.info(f"📭 Zatím nejsou žádné newslettery pro divizi {divize_name}.")
            return

        for cílová_skupina in ["Obchodní partneři", "Koncový zákazník", "Nový koncový zákazník"]:
            group_newsletters = [n for n in divize_newsletters if n["Cílová skupina"] == cílová_skupina]

            if not group_newsletters:
                continue

            st.subheader(f"📋 {cílová_skupina}")
            render_tabulka(group_newsletters, divize_name, cílová_skupina)
            st.markdown("<br>", unsafe_allow_html=True)

    # ── Vyplnění záložek ───────────────────────────────────────────────────────

    with newsletter_tabs[0]:
        st.header("📦 Nábytek")
        render_divize_tab("Nábytek")

    with newsletter_tabs[1]:
        st.header("🏢 Haly")
        render_divize_tab("Haly")

    with newsletter_tabs[2]:
        st.header("🔧 SySEL")
        render_divize_tab("SySEL")

    with newsletter_tabs[3]:
        st.header("📈 Celkový souhrn")

        if not st.session_state.newsletters:
            st.info("📭 Zatím nejsou žádné newslettery. Přidej je pomocí formuláře v levém panelu.")
        else:
            # Filtr
            st.subheader("🔍 Filtrování podle newsletteru")
            newsletter_names = [n["Název"] for n in st.session_state.newsletters]
            selected = st.selectbox(
                "Vyber newsletter",
                ["--- Všechny newslettery ---"] + newsletter_names,
                key="newsletter_selector"
            )

            # Detail vybraného newsletteru
            if selected != "--- Všechny newslettery ---":
                st.subheader(f"📋 Detail: {selected}")
                filtered = [n for n in st.session_state.newsletters if n["Název"] == selected]
                df_detail = pd.DataFrame(filtered)
                df_detail["Datum"] = pd.to_datetime(df_detail["Datum"]).dt.strftime("%d.%m.%Y")
                df_detail["CTR %"] = df_detail["CTR %"].map(lambda x: f"{x:.2f} %")
                df_detail["OP %"] = df_detail["OP %"].map(lambda x: f"{x:.2f} %")
                cols_order = ["Datum", "Divize", "Cílová skupina", "Odesláno", "Doručeno",
                              "Otevření (Q)", "Opakované (T)", "Prokliky (W)", "Odhlášení", "CTR %", "OP %"]
                st.dataframe(df_detail[cols_order], use_container_width=True, hide_index=True)
                st.markdown("<br>", unsafe_allow_html=True)

            # Souhrnná tabulka
            st.subheader("📊 Souhrnná tabulka – Všechna data")

            summary = {}
            for n in st.session_state.newsletters:
                g = n["Cílová skupina"]
                if g not in summary:
                    summary[g] = {
                        "Odesláno": 0, "Doručeno": 0,
                        "Otevření (Q)": 0, "Opakované (T)": 0,
                        "Prokliky (W)": 0, "Odhlášení": 0
                    }
                for key in summary[g]:
                    summary[g][key] += n[key]

            rows = []
            tot = {
                "Odesláno": 0, "Doručeno": 0,
                "Otevření (Q)": 0, "Opakované (T)": 0,
                "Prokliky (W)": 0, "Odhlášení": 0
            }

            for group, data in summary.items():
                odesláno = data["Odesláno"]
                ctr = (data["Prokliky (W)"] / odesláno * 100) if odesláno > 0 else 0
                op = ((data["Otevření (Q)"] + data["Opakované (T)"]) / odesláno * 100) if odesláno > 0 else 0

                rows.append({
                    "Cílová skupina": group,
                    "Odesláno": odesláno,
                    "Doručeno": data["Doručeno"],
                    "Otevření (Q)": data["Otevření (Q)"],
                    "Opakované (T)": data["Opakované (T)"],
                    "Prokliky (W)": data["Prokliky (W)"],
                    "Odhlášení": data["Odhlášení"],
                    "CTR %": f"{ctr:.2f} %",
                    "OP %": f"{op:.2f} %"
                })

                for key in tot:
                    tot[key] += data[key]

            total_ctr = (tot["Prokliky (W)"] / tot["Odesláno"] * 100) if tot["Odesláno"] > 0 else 0
            total_op = ((tot["Otevření (Q)"] + tot["Opakované (T)"]) / tot["Odesláno"] * 100) if tot["Odesláno"] > 0 else 0

            rows.append({
                "Cílová skupina": "🎯 CELKEM",
                "Odesláno": tot["Odesláno"],
                "Doručeno": tot["Doručeno"],
                "Otevření (Q)": tot["Otevření (Q)"],
                "Opakované (T)": tot["Opakované (T)"],
                "Prokliky (W)": tot["Prokliky (W)"],
                "Odhlášení": tot["Odhlášení"],
                "CTR %": f"{total_ctr:.2f} %",
                "OP %": f"{total_op:.2f} %"
            })

            st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
