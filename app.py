import time
import streamlit as st
import math
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Banca Institucional | Calculadora de Ingresos",
    page_icon="🏦",
    layout="wide"
)

# ============ ESTILOS (look & feel) ============
st.markdown("""
<style>
/* Ajustes generales */
.block-container { padding-top: 1.2rem; padding-bottom: 2rem; }
h1, h2, h3 { letter-spacing: -0.02em; }

/* HERO */
.hero {
    padding: 26px 26px 18px 26px;
    border-radius: 18px;
    border: 1px solid rgba(120,120,120,0.25);
    background: linear-gradient(135deg, rgba(10,10,10,0.06), rgba(10,10,10,0.02));
}
.hero-title {
    font-size: 40px;
    font-weight: 800;
    margin: 0;
}
.hero-sub {
    margin-top: 8px;
    font-size: 15px;
    opacity: 0.85;
}
.badge {
    display: inline-block;
    margin-top: 10px;
    padding: 6px 10px;
    border-radius: 999px;
    border: 1px solid rgba(120,120,120,0.25);
    background: rgba(255,255,255,0.35);
    font-size: 12px;
    opacity: 0.9;
}

/* Cards */
.card {
    padding: 16px 16px 12px 16px;
    border-radius: 16px;
    border: 1px solid rgba(120,120,120,0.25);
    background: rgba(255,255,255,0.35);
}
.card h3 { margin: 0 0 4px 0; }
.card p { margin: 0; opacity: 0.85; }

/* Sidebar */
section[data-testid="stSidebar"] {
    border-right: 1px solid rgba(120,120,120,0.18);
}
</style>
""", unsafe_allow_html=True)


# ============ MENÚ LATERAL ============
st.sidebar.markdown("## 🧭 Menú")
vista = st.sidebar.radio(
    "Elige una vista",
    ["Inicio", "Vista Cliente", "Vista Cartera", "Depósitos", "Colocaciones", "ROF", "INOF"],
    index=0
)

st.sidebar.markdown("---")
st.sidebar.caption("Tip: Depósitos ya está operativo (ingreso objetivo → saldo requerido).")


# ============ HOME / INICIO ============
def render_inicio():
    st.markdown("""
    <div class="hero">
        <div class="hero-title">Bienvenido a la Calculadora de Ingresos<br/>de la Banca Institucional</div>
        <div class="hero-sub">
            Dashboard modular para estimación de ingresos, spreads, saldos promedio y vistas por cliente/cartera.
            Diseñado para uso interno y para usuarios no técnicos.
        </div>
        <div class="badge">⚡ Interactivo • 📊 Visual • 🏦 Banca Institucional</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

           # ======= CRONÓMETRO FIN DE AÑO (pro, blanco, dark, auto-reset) =======
    components.html(
        """
        <div style="
            margin-top: 10px;
            padding: 18px 18px 14px 18px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.10);
            background: radial-gradient(1200px 400px at 15% 20%, rgba(56,189,248,0.20), rgba(0,0,0,0.00)),
                        radial-gradient(900px 380px at 80% 60%, rgba(168,85,247,0.18), rgba(0,0,0,0.00)),
                        linear-gradient(135deg, rgba(10,10,10,0.92), rgba(15,15,15,0.88));
            box-shadow: 0 10px 30px rgba(0,0,0,0.35);
            color: #ffffff;
        ">
          <div style="display:flex; align-items:flex-end; justify-content:space-between; gap:12px; flex-wrap:wrap;">
            <div>
              <div style="font-weight:900; font-size:18px; letter-spacing:-0.02em;">
                ⏳ Countdown a cierre de año
              </div>
              <div id="targetLabel" style="margin-top:4px; opacity:0.8; font-size:12px;">
                —
              </div>
            </div>
            <div style="
                padding: 6px 10px;
                border-radius: 999px;
                border: 1px solid rgba(255,255,255,0.14);
                background: rgba(255,255,255,0.06);
                font-size: 12px;
                opacity: 0.95;
            ">
              Lima (GMT-5)
            </div>
          </div>

          <div style="margin-top:14px; display:flex; gap:12px; flex-wrap:wrap;">
            <div class="tile">
              <div id="d" class="num">--</div>
              <div class="lbl">DÍAS</div>
            </div>
            <div class="tile">
              <div id="h" class="num">--</div>
              <div class="lbl">HORAS</div>
            </div>
            <div class="tile">
              <div id="m" class="num">--</div>
              <div class="lbl">MIN</div>
            </div>
            <div class="tile">
              <div id="s" class="num">--</div>
              <div class="lbl">SEG</div>
            </div>
          </div>

          <div style="margin-top:12px; opacity:0.85; font-size:12px;">
            Actualiza en tiempo real. Auto-reset al iniciar el siguiente año.
          </div>
        </div>

        <style>
          .tile{
            padding: 12px 14px;
            border-radius: 16px;
            border: 1px solid rgba(255,255,255,0.12);
            background: rgba(255,255,255,0.06);
            backdrop-filter: blur(8px);
            min-width: 110px;
          }
          .num{
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
            font-size: 36px;
            font-weight: 900;
            line-height: 1;
            letter-spacing: -0.03em;
            color: #ffffff;
          }
          .lbl{
            margin-top: 8px;
            font-size: 11px;
            letter-spacing: 0.12em;
            opacity: 0.75;
            color: #ffffff;
          }
        </style>

        <script>
          function pad2(n){ return String(n).padStart(2,'0'); }

          function getTarget(now){
            // Cierre del año: 31/12 23:59:59 (hora local del navegador)
            const y = now.getFullYear();
            return new Date(y, 11, 31, 23, 59, 59);
          }

          function update(){
            const now = new Date();
            let target = getTarget(now);

            // Si ya pasó el cierre, apuntar al cierre del siguiente año
            if (now.getTime() > target.getTime()){
              target = new Date(now.getFullYear() + 1, 11, 31, 23, 59, 59);
            }

            const diffMs = target.getTime() - now.getTime();
            const totalSec = Math.max(0, Math.floor(diffMs/1000));

            const days = Math.floor(totalSec / 86400);
            const hours = Math.floor((totalSec % 86400) / 3600);
            const mins = Math.floor((totalSec % 3600) / 60);
            const secs = totalSec % 60;

            document.getElementById('d').textContent = days;
            document.getElementById('h').textContent = pad2(hours);
            document.getElementById('m').textContent = pad2(mins);
            document.getElementById('s').textContent = pad2(secs);

            const y = target.getFullYear();
            document.getElementById('targetLabel').textContent = `Cierra: 31/12/${y} 23:59:59`;
          }

          update();
          setInterval(update, 1000);
        </script>
        """,
        height=240
    )


    # KPIs demo (luego los conectamos a data real)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Clientes activos (demo)", "128", "+6")
    c2.metric("Saldo prom. (demo)", "S/ 1,250MM", "+2.1%")
    c3.metric("Spread prom. (demo)", "3.20%", "+15bp")
    c4.metric("Ingreso anual (demo)", "S/ 40.5MM", "+4.8%")

    st.write("")
    left, right = st.columns([1.2, 1])

    with left:
        st.markdown('<div class="card"><h3>📈 Panel estadístico</h3><p>Gráficos de ejemplo (placeholders) para dar look profesional. Luego los conectamos a data real o CSV/Excel.</p></div>', unsafe_allow_html=True)
        st.write("")
        # Gráfico simple placeholder
        st.line_chart({"Ingreso (demo)": [12, 14, 11, 15, 18, 17, 20, 22, 21, 24, 26, 28]})
        st.caption("Evolución mensual (demo)")

    with right:
        st.markdown('<div class="card"><h3>🧩 Módulos</h3><p>Selecciona una vista en el menú. Cada módulo es un cascarón listo para ir agregando lógica.</p></div>', unsafe_allow_html=True)
        st.write("")
        st.bar_chart({"Depósitos (demo)": [40, 55, 52, 60, 70], "Colocaciones (demo)": [35, 38, 42, 47, 50]})
        st.caption("Distribución (demo)")

    st.write("")
    st.info("✅ **Depósitos** ya está operativo. Entra al menú y prueba el cálculo con animación.")


# ============ DEPÓSITOS (TU PÁGINA ACTUAL) ============
def render_depositos():
    st.title("💰 Depósitos | Ingreso objetivo → Saldo requerido")

    st.markdown(
        """
        <div class="card">
          <h3>1) Define tu objetivo</h3>
          <p>Ingresa tu ingreso anual objetivo y el spread esperado (CF − tasa a remunerar). Calculamos el saldo promedio mensual requerido.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.write("")

    colA, colB = st.columns(2)

    with colA:
        ingreso_objetivo = st.number_input(
            "¿Cuál es tu ingreso objetivo anual? (S/)",
            min_value=0.0,
            value=1_000_000.0,
            step=10_000.0,
            format="%.2f",
            help="Esto es T2 en tu Excel."
        )

    with colB:
        costo_fondos_pct = st.number_input(
            "Costo de fondos anual (%)",
            min_value=0.0,
            value=6.00,
            step=0.10,
            format="%.2f"
        )
        tasa_remunerar_pct = st.number_input(
            "Tasa a remunerar anual (%)",
            min_value=0.0,
            value=2.00,
            step=0.10,
            format="%.2f",
            help="Ej: tasa que pagas por depósitos/cuentas según tu mix."
        )

    spread_anual = (costo_fondos_pct - tasa_remunerar_pct) / 100.0
    st.caption(f"Spread anual (CF − Rem): **{spread_anual*100:.2f}%**")

    if spread_anual <= 0:
        st.error("El spread anual es ≤ 0%. Con ese spread no puedes calcular un saldo requerido (sería infinito o negativo).")
        return

    # Igual a tu Excel: r_m = (1+H15)^(1/12)-1
    r_m = (1 + spread_anual) ** (1/12) - 1
    den = r_m * 12

    if den <= 0:
        st.error("La conversión a tasa mensual dio un denominador no válido. Revisa los inputs.")
        return

    saldo_objetivo = ingreso_objetivo / den

    st.divider()

    st.subheader("📌 Saldo promedio mensual requerido")

    placeholder = st.empty()
    steps = 35
    for i in range(steps + 1):
        x = saldo_objetivo * (i / steps)
        placeholder.metric(
            label="Saldo promedio mensual objetivo (S/)",
            value=f"S/ {x:,.2f}",
        )
        time.sleep(0.015)

    c1, c2 = st.columns(2)
    c1.metric("Tasa mensual efectiva (de spread)", f"{r_m*100:.4f}%")
    c2.metric("Ingreso mensual implícito", f"S/ {(saldo_objetivo*r_m):,.2f}")

    with st.expander("Fórmula usada (igual a tu Excel)"):
        st.write("**Saldo objetivo = Ingreso objetivo / (((1 + Spread)^(1/12) − 1) × 12)**")
        st.write("Donde **Spread = Costo de fondos − Tasa a remunerar** (anual).")

    st.write("")
    st.markdown(
        """
        <div class="card">
          <h3>(Opcional) Calcular saldo promedio requerido para llegar a un ingreso en N meses</h3>
          <p>
            Define un ingreso objetivo para un periodo (ej. 3, 4, 6 meses). Calculamos el saldo promedio requerido.
            Además, si ya transcurrieron algunos meses con un saldo real, estimamos el saldo necesario en los meses restantes.
          </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    colX, colY, colZ = st.columns([1, 1, 1])

    with colX:
        ingreso_obj_periodo = st.number_input(
            "Ingreso objetivo del periodo (S/)",
            min_value=0.0,
            value=300_000.0,
            step=5_000.0,
            format="%.2f",
            help="Ingreso objetivo para N meses (no anual)."
        )

    with colY:
        n_meses = st.number_input(
            "¿En cuántos meses quieres lograrlo?",
            min_value=1,
            max_value=60,
            value=6,
            step=1,
            help="Ej. 3, 4, 6, 12..."
        )

    with colZ:
        # Reusamos CF y tasa a remunerar del bloque superior.
        st.caption("Usando el mismo CF y tasa a remunerar de arriba ✅")
        st.write("")

    # Recalcular r_m con el spread de arriba (ya existe: spread_anual)
    r_m_periodo = (1 + spread_anual) ** (1/12) - 1

    if r_m_periodo <= 0:
        st.error("La tasa mensual efectiva (derivada del spread) no es válida para este cálculo.")
        return

    saldo_req_periodo = ingreso_obj_periodo / (r_m_periodo * float(n_meses))

    st.write("")
    st.subheader("📌 Saldo promedio requerido para el periodo")

    ph2 = st.empty()
    steps2 = 30
    for i in range(steps2 + 1):
        x = saldo_req_periodo * (i / steps2)
        ph2.metric("Saldo promedio requerido (S/)", f"S/ {x:,.2f}")
        time.sleep(0.012)

    st.caption(f"Fórmula: Saldo = Ingreso / (r_m × N), con r_m = (1+Spread)^(1/12) − 1")

    st.divider()

    st.markdown("#### 🧠 Plan de cierre del periodo (si ya avanzaste algunos meses)")
    colP, colQ, colR = st.columns(3)

    with colP:
        meses_transcurridos = st.number_input(
            "¿Cuántos meses ya tuviste saldo promedio?",
            min_value=0,
            max_value=int(n_meses),
            value=min(4, int(n_meses)),
            step=1,
            help="Si recién empiezas, pon 0."
        )

    with colQ:
        saldo_prom_hasta_hoy = st.number_input(
            "Saldo promedio logrado hasta hoy (S/)",
            min_value=0.0,
            value=0.0,
            step=100_000.0,
            format="%.2f",
            help="Promedio de saldos de los meses ya transcurridos."
        )

    with colR:
        st.metric("Meses restantes", f"{int(n_meses - meses_transcurridos)}")

    meses_restantes = int(n_meses - meses_transcurridos)

    if meses_restantes == 0:
        # Ya terminó el periodo: compara ingreso logrado vs objetivo usando saldo promedio del periodo completo
        ingreso_logrado = saldo_prom_hasta_hoy * r_m_periodo * float(n_meses)
        gap_ing = ingreso_obj_periodo - ingreso_logrado
        if gap_ing <= 0:
            st.success(f"✅ Con tu saldo promedio, estimas **S/ {ingreso_logrado:,.2f}** y superas la meta por **S/ {abs(gap_ing):,.2f}**.")
        else:
            st.warning(f"⚠️ Con tu saldo promedio, estimas **S/ {ingreso_logrado:,.2f}** y te falta **S/ {gap_ing:,.2f}**.")
    else:
        # Queremos hallar el saldo promedio requerido en los meses restantes (S_rest)
        # Para que el promedio ponderado del periodo llegue a saldo_req_periodo:
        # (meses_transcurridos * saldo_hoy + meses_restantes * S_rest) / n_meses = saldo_req_periodo
        # => S_rest = (saldo_req_periodo*n_meses - meses_transcurridos*saldo_hoy) / meses_restantes
        saldo_req_restantes = ((saldo_req_periodo * float(n_meses)) - (float(meses_transcurridos) * saldo_prom_hasta_hoy)) / float(meses_restantes)
        saldo_req_restantes = max(saldo_req_restantes, 0.0)  # no mostrar negativo

        st.write("")
        st.markdown("### 🎯 Saldo objetivo para los meses restantes")

        ph3 = st.empty()
        steps3 = 28
        for i in range(steps3 + 1):
            x = saldo_req_restantes * (i / steps3)
            ph3.metric("Saldo promedio requerido en meses restantes (S/)", f"S/ {x:,.2f}")
            time.sleep(0.012)

        # Validación / lectura tipo negocio
        ingreso_estimado_hoy = saldo_prom_hasta_hoy * r_m_periodo * float(meses_transcurridos)
        ingreso_req_total = ingreso_obj_periodo
        ingreso_restante_req = max(ingreso_req_total - ingreso_estimado_hoy, 0.0)

        st.caption(
            f"Con **{meses_transcurridos}** meses a saldo **S/ {saldo_prom_hasta_hoy:,.0f}**, "
            f"tu ingreso estimado acumulado es ~ **S/ {ingreso_estimado_hoy:,.2f}**. "
            f"Te queda por generar ~ **S/ {ingreso_restante_req:,.2f}** en **{meses_restantes}** meses."
        )
    st.write("")
    st.markdown(
        """
        <div class="card">
          <h3>📅 Calendario Ene–Dic (simulación por cliente)</h3>
          <p>
            Ingresa saldos por mes (puedes dejar meses vacíos). Calculamos ingreso acumulado, saldo promedio actual,
            y sugerimos el saldo en meses vacíos para alcanzar el ingreso objetivo anual.
            También puedes acumular resultados para probar varios clientes/escenarios.
          </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.write("")

    # -------- Inputs del calendario (re-pregunta) --------

    cA, cB, cC, cD = st.columns(4)
    with cA:
        ingreso_obj_anual_cal = st.number_input(
            "Ingreso objetivo anual (S/) [Calendario]",
            min_value=0.0, value=1_000_000.0, step=10_000.0, format="%.2f",
            key="cal_ingreso_obj"
        )
    with cB:
        saldo_obj_anual_cal = st.number_input(
            "Saldo promedio objetivo anual (S/) [Calendario]",
            min_value=0.0, value=50_000_000.0, step=500_000.0, format="%.2f",
            key="cal_saldo_obj"
        )
    with cC:
        cf_cal_pct = st.number_input(
            "Costo de fondos anual (%) [Calendario]",
            min_value=0.0, value=6.00, step=0.10, format="%.2f",
            key="cal_cf"
        )
    with cD:
        rem_cal_pct = st.number_input(
            "Tasa a remunerar anual (%) [Calendario]",
            min_value=0.0, value=2.00, step=0.10, format="%.2f",
            key="cal_rem"
        )
    

    spread_cal = (cf_cal_pct - rem_cal_pct) / 100.0
    st.caption(f"Spread anual (CF − Rem) [Calendario]: **{spread_cal*100:.2f}%**")

    if spread_cal <= 0:
        st.error("En Calendario: el spread anual es ≤ 0%. Ajusta CF o tasa a remunerar.")
        return

    r_m_cal = (1 + spread_cal) ** (1/12) - 1
    if r_m_cal <= 0:
        st.error("En Calendario: la tasa mensual efectiva derivada del spread no es válida.")
        return

    st.write("")

    # -------- Calendario Ene–Dic (inputs que permiten vacío) --------
    meses = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]

    def parse_monto(txt: str):
        txt = (txt or "").strip()
        if txt == "":
            return None
        # permite "50,000,000" o "50000000" o "50 000 000"
        cleaned = txt.replace(" ", "").replace(",", "")
        try:
            v = float(cleaned)
            return v if v >= 0 else None
        except:
            return None

    # Grid 3x4
    st.markdown("#### Saldos por mes (S/)")
    valores = []
    cols = st.columns(3)
    for i, m in enumerate(meses):
        with cols[i % 3]:
            txt = st.text_input(
                f"{m}",
                value=st.session_state.get(f"cal_{i}_txt", ""),
                key=f"cal_{i}_txt",
                placeholder="Ej: 50000000 (vacío permitido)"
            )
            valores.append(parse_monto(txt))

        # -------- Cálculos: meses llenos / vacíos --------
    llenos = [(i, v) for i, v in enumerate(valores) if v is not None]
    vacios = [i for i, v in enumerate(valores) if v is None]

    n_llenos = len(llenos)
    n_vacios = len(vacios)

    suma_saldos_llenos = sum(v for _, v in llenos)  # suma de saldos (meses llenos)
    ingreso_acum = suma_saldos_llenos * r_m_cal      # ingreso acumulado por meses llenos (suma mensual)

    saldo_prom_actual = (suma_saldos_llenos / n_llenos) if n_llenos > 0 else 0.0

    # --- Meta de INGRESO (ya la tenías) ---
    suma_saldos_req_total = (ingreso_obj_anual_cal / r_m_cal) if ingreso_obj_anual_cal > 0 else 0.0
    suma_saldos_faltante = max(suma_saldos_req_total - suma_saldos_llenos, 0.0)

    saldo_sugerido_vacios = (suma_saldos_faltante / n_vacios) if n_vacios > 0 else 0.0

    # Ingreso proyectado anual usando meses llenos + sugeridos
    suma_saldos_proyectada = suma_saldos_llenos + (saldo_sugerido_vacios * n_vacios)
    ingreso_proyectado = suma_saldos_proyectada * r_m_cal

    # --- Meta de SALDO PROMEDIO (nuevo) ---
    # (suma_saldos_llenos + suma_saldos_restantes) / 12 = saldo_obj
    # => suma_saldos_restantes = 12*saldo_obj - suma_saldos_llenos
    suma_saldos_req_por_saldo = max((12 * saldo_obj_anual_cal) - suma_saldos_llenos, 0.0)

    # Saldo requerido en meses vacíos para alcanzar el saldo promedio objetivo
    saldo_req_vacios_por_saldo = (suma_saldos_req_por_saldo / n_vacios) if n_vacios > 0 else 0.0

    # Promedio anual proyectado si llenas vacíos con ese saldo requerido
    suma_saldos_proj_por_saldo = suma_saldos_llenos + (saldo_req_vacios_por_saldo * n_vacios)
    saldo_prom_proy_por_saldo = suma_saldos_proj_por_saldo / 12

    st.divider()



    # -------- Panel de resultados (lo que pediste) --------
    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Tasa mensual efectiva (spread)", f"{r_m_cal*100:.4f}%")
    r2.metric("Ingreso acumulado (meses llenos)", f"S/ {ingreso_acum:,.2f}")
    r3.metric("Saldo promedio actual (meses llenos)", f"S/ {saldo_prom_actual:,.2f}")
    r4.metric("Ingreso proyectado anual", f"S/ {ingreso_proyectado:,.2f}")

    st.write("")
    st.markdown("#### Sugerencias automáticas para meses vacíos")

    if n_vacios == 0:
        st.success("✅ No hay meses vacíos. Ya modelaste todo el año.")
    else:
        colS1, colS2 = st.columns(2)

        with colS1:
            st.info(
                f"🎯 **Para cumplir ingreso objetivo**\n\n"
                f"Meses vacíos: **{n_vacios}**\n\n"
                f"Saldo sugerido por mes vacío: **S/ {saldo_sugerido_vacios:,.2f}**"
            )

        with colS2:
            st.info(
                f"🏁 **Para cerrar con saldo promedio objetivo**\n\n"
                f"Meses vacíos: **{n_vacios}**\n\n"
                f"Saldo requerido por mes vacío: **S/ {saldo_req_vacios_por_saldo:,.2f}**\n\n"
                f"Promedio anual proyectado (con ese plan): **S/ {saldo_prom_proy_por_saldo:,.2f}**"
            )



    # Mostrar mini-tabla (mes → saldo usado)
    with st.expander("Ver detalle por mes (usado vs vacío)"):
        for i, m in enumerate(meses):
            if valores[i] is None:
                st.write(f"- {m}: *(vacío)* → sugerido **S/ {saldo_sugerido_vacios:,.2f}**")
            else:
                st.write(f"- {m}: **S/ {valores[i]:,.2f}**")

    st.divider()

  

    # -------- ACUMULADOR (tipo juego) --------
    st.markdown("### 🧾 ACUMULADO (para probar clientes/escenarios)")

    tipo_saldo = st.radio(
        "Clasificación del saldo a acumular",
        ["Saldo eficiente", "Saldo no eficiente"],
        horizontal=True
    )

    # --- Estados acumulador eficiente / no eficiente ---
    if "acc_eff_ops" not in st.session_state:
        st.session_state.acc_eff_ops = []   # lista de operaciones eficientes
    if "acc_ineff_ops" not in st.session_state:
        st.session_state.acc_ineff_ops = [] # lista de operaciones no eficientes
    if "acc_eff_count" not in st.session_state:
        st.session_state.acc_eff_count = 0
    if "acc_ineff_count" not in st.session_state:
        st.session_state.acc_ineff_count = 0

    
    if "acc_ingreso" not in st.session_state:
        st.session_state.acc_ingreso = 0.0
    if "acc_balance_sum" not in st.session_state:
        st.session_state.acc_balance_sum = 0.0
    if "acc_meses" not in st.session_state:
        st.session_state.acc_meses = 0

    colU, colV, colW = st.columns([1, 1, 1])
    with colU:
            nombre_tag = st.text_input("Etiqueta (opcional)", value="", placeholder="Ej: Cliente X / Escenario 1", key="acc_tag")

            if st.button("➕ ACUMULAR (meses llenos)", use_container_width=True):
                tag = nombre_tag.strip()
                if tag == "":
                    if tipo_saldo == "Saldo eficiente":
                        st.session_state.acc_eff_count += 1
                        tag = f"Eficiente {st.session_state.acc_eff_count}"
                    else:
                        st.session_state.acc_ineff_count += 1
                        tag = f"No eficiente {st.session_state.acc_ineff_count}"

                op = {
                    "Etiqueta": tag,
                    "Meses": int(n_llenos),
                    "Saldo suma (S/)": float(suma_saldos_llenos),
                    "Saldo prom (S/)": float(saldo_prom_actual),
                    "Ingreso (S/)": float(ingreso_acum),
                }

                if tipo_saldo == "Saldo eficiente":
                    st.session_state.acc_eff_ops.append(op)
                else:
                    st.session_state.acc_ineff_ops.append(op)

                st.success(f"Acumulado en: {tipo_saldo} ✅")
           


    with colV:
            if st.button("🧹 RESET ACUMULADO (todo)", use_container_width=True):
                st.session_state.acc_eff_ops = []
                st.session_state.acc_ineff_ops = []
                st.session_state.acc_eff_count = 0
                st.session_state.acc_ineff_count = 0
                st.warning("Acumulado reiniciado (eficiente y no eficiente).")



    with colW:
        # opcional: acumular proyección completa (llenos + sugeridos)
        if st.button("➕ ACUMULAR (proyección año)", use_container_width=True):
            st.session_state.acc_ingreso += ingreso_proyectado
            st.session_state.acc_balance_sum += suma_saldos_proyectada
            st.session_state.acc_meses += 12

    acc_prom = (st.session_state.acc_balance_sum / st.session_state.acc_meses) if st.session_state.acc_meses > 0 else 0.0

    a1, a2, a3 = st.columns(3)
    a1.metric("Ingreso ACUMULADO (S/)", f"S/ {st.session_state.acc_ingreso:,.2f}")
    a2.metric("Meses ACUMULADOS", f"{st.session_state.acc_meses}")
    a3.metric("Saldo promedio ACUMULADO (S/)", f"S/ {acc_prom:,.2f}")

    st.markdown("### 📋 Acumulado por clasificación")

    colT1, colT2 = st.columns(2)

    def resumen_ops(ops):
        if len(ops) == 0:
            return 0.0, 0.0, 0
        total_ing = sum(o["Ingreso (S/)"] for o in ops)
        total_suma_saldo = sum(o["Saldo suma (S/)"] for o in ops)
        total_meses = sum(o["Meses"] for o in ops)
        saldo_prom = (total_suma_saldo / total_meses) if total_meses > 0 else 0.0
        return total_ing, saldo_prom, total_meses

    with colT1:
        st.subheader("✅ Saldo eficiente")
        if len(st.session_state.acc_eff_ops) == 0:
            st.info("Sin registros eficientes aún.")
        else:
            st.table(st.session_state.acc_eff_ops)
        tot_ing, tot_prom, tot_meses = resumen_ops(st.session_state.acc_eff_ops)
        st.metric("Total ingresos (eficiente)", f"S/ {tot_ing:,.2f}")
        st.metric("Saldo promedio mensual logrado (eficiente)", f"S/ {tot_prom:,.2f}")

    with colT2:
        st.subheader("⚠️ Saldo no eficiente")
        if len(st.session_state.acc_ineff_ops) == 0:
            st.info("Sin registros no eficientes aún.")
        else:
            st.table(st.session_state.acc_ineff_ops)
        tot_ing2, tot_prom2, tot_meses2 = resumen_ops(st.session_state.acc_ineff_ops)
        st.metric("Total ingresos (no eficiente)", f"S/ {tot_ing2:,.2f}")
        st.metric("Saldo promedio mensual logrado (no eficiente)", f"S/ {tot_prom2:,.2f}")

        st.write("")

def render_colocaciones():
    st.title("🏦 Colocaciones | Meta anual → Saldo promedio requerido")

    st.markdown(
        """
        <div class="card">
          <h3>1) Define tu meta de ingresos</h3>
          <p>
            Ingresa tu meta anual de ingresos por colocaciones, tu spread promedio anual y la duración (meses).
            Calculamos el saldo promedio requerido usando tu fórmula (equivalente a LET en Excel).
          </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        meta_anual_col = st.number_input(
            "Meta anual de ingresos (S/)",
            min_value=0.0,
            value=1_000_000.0,
            step=10_000.0,
            format="%.2f",
            help="Esto es T2 en tu Excel."
        )

    with col2:
        spread_pct = st.number_input(
            "Spread promedio anual (%)",
            min_value=0.0,
            value=4.00,
            step=0.10,
            format="%.2f",
            help="Esto es H9 en tu Excel (spread anual)."
        )

    with col3:
        m = st.number_input(
            "Duración de las colocaciones (meses)",
            min_value=1,
            max_value=12,
            value=6,
            step=1,
            help="Máximo 12 meses."
        )

    spread = spread_pct / 100.0

    if spread <= 0:
        st.error("El spread debe ser > 0 para calcular el saldo requerido.")
        return

    # r = (1+H9)^(1/12) - 1
    r = (1 + spread) ** (1/12) - 1
    if r <= 0:
        st.error("La tasa mensual efectiva derivada del spread no es válida.")
        return

    # S = m*(25-m)/2  (replicando tu Excel)
    S = (m * (25 - m)) / 2

    if S <= 0:
        st.error("El factor S salió no válido. Revisa el rango de meses.")
        return

    saldo_req = meta_anual_col / (r * S)

    st.divider()

    a, b, c, d = st.columns(4)
    a.metric("Tasa mensual efectiva (r)", f"{r*100:.4f}%")
    b.metric("Meses (m)", f"{int(m)}")
    c.metric("Factor S = m(25−m)/2", f"{S:,.2f}")
    d.metric("Saldo promedio requerido (S/)", f"S/ {saldo_req:,.2f}")

    # Animación tipo “rolling”
    st.subheader("📌 Saldo promedio requerido (animado)")
    ph = st.empty()
    steps = 35
    for i in range(steps + 1):
        x = saldo_req * (i / steps)
        ph.metric("Saldo promedio requerido (S/)", f"S/ {x:,.2f}")
        time.sleep(0.012)

    with st.expander("Fórmula (igual a tu LET)"):
        st.write("**r = (1 + Spread)^(1/12) − 1**")
        st.write("**S = m × (25 − m) / 2**")
        st.write("**Saldo requerido = Meta anual / (r × S)**")
        st.caption("Replicado tal cual de tu Excel para consistencia.")

    st.write("")
    st.markdown(
        """
        <div class="card">
          <h3>🧮 Calculadora de ingresos acumulable (impacto en el año)</h3>
          <p>
            Modela colocaciones individuales: spread, monto, plazo y mes de desembolso.
            Calcula el ingreso total de la colocación y el ingreso que impacta este año (solo meses dentro del año).
            Luego acumula operaciones en una tabla con un botón.
          </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.write("")

    # ---------- Estado para acumulación ----------
    if "coloc_ops" not in st.session_state:
        st.session_state.coloc_ops = []  # lista de dicts: {"nombre":..., "ing_anio":..., "ing_total":...}
    if "coloc_count" not in st.session_state:
        st.session_state.coloc_count = 0

    left, right = st.columns([1.2, 1])

    with left:
        st.subheader("Nueva colocación")

        nombre = st.text_input("Nombre de la empresa (opcional)", value="", placeholder="Ej: Pacífico")

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            spread2_pct = st.number_input("Spread (%)", min_value=0.0, value=4.00, step=0.10, format="%.2f", key="col_spread2")
        with c2:
            monto = st.number_input("Monto a colocar (S/)", min_value=0.0, value=5_000_000.0, step=100_000.0, format="%.2f", key="col_monto")
        with c3:
            plazo = st.number_input("Plazo (meses)", min_value=1, max_value=12, value=6, step=1, key="col_plazo")
        with c4:
            mes_desembolso = st.selectbox(
                "Mes de desembolso",
                ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"],
                index=8,  # Septiembre por defecto
                key="col_mes"
            )

        # Convertir mes a número 1..12
        meses = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
        mes_num = meses.index(mes_desembolso) + 1

        spread2 = spread2_pct / 100.0
        if spread2 <= 0:
            st.error("El spread debe ser > 0.")
            ing_mensual = 0.0
            ing_total = 0.0
            ing_anio = 0.0
        else:
            # r_m = (1+spread)^(1/12) - 1 (igual criterio que depósitos)
            r_m2 = (1 + spread2) ** (1/12) - 1

            ing_mensual = monto * r_m2
            ing_total = ing_mensual * plazo

            # Meses que caen en el año actual:
            # desde mes_desembolso hasta diciembre inclusive
            meses_disponibles_anio = max(12 - mes_num + 1, 0)
            meses_impactan_anio = min(plazo, meses_disponibles_anio)

            ing_anio = ing_mensual * meses_impactan_anio

        st.write("")
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Ingreso mensual", f"S/ {ing_mensual:,.2f}")
        k2.metric("Ingreso total colocación", f"S/ {ing_total:,.2f}")
        k3.metric("Meses que impactan este año", f"{int(min(plazo, max(12-mes_num+1, 0)))}")
        k4.metric("Ingreso que impacta este año", f"S/ {ing_anio:,.2f}")

        st.write("")
        b1, b2 = st.columns(2)

        with b1:
            if st.button("➕ ACUMULAR", use_container_width=True):
                st.session_state.coloc_count += 1
                nombre_final = nombre.strip()
                if nombre_final == "":
                    nombre_final = f"Colocación {st.session_state.coloc_count}"

                st.session_state.coloc_ops.append({
                    "Nombre": nombre_final,
                    "Mes": mes_desembolso,
                    "Plazo (m)": int(plazo),
                    "Monto (S/)": float(monto),
                    "Spread (%)": float(spread2_pct),
                    "Ingreso año (S/)": float(ing_anio),
                    "Ingreso total (S/)": float(ing_total),
                })
                st.success(f"Acumulado: {nombre_final}")

        with b2:
            if st.button("🧹 LIMPIAR ACUMULADO", use_container_width=True):
                st.session_state.coloc_ops = []
                st.session_state.coloc_count = 0
                st.warning("Acumulado reiniciado a 0.")

    with right:
        st.subheader("📋 Operaciones acumuladas")

        if len(st.session_state.coloc_ops) == 0:
            st.info("Aún no has acumulado colocaciones.")
        else:
            # Tabla simple con st.table (sin pandas)
            st.table(st.session_state.coloc_ops)

            total_anio = sum(op["Ingreso año (S/)"] for op in st.session_state.coloc_ops)
            total_total = sum(op["Ingreso total (S/)"] for op in st.session_state.coloc_ops)

            st.write("")
            t1, t2 = st.columns(2)
            t1.metric("TOTAL ingreso en el año", f"S/ {total_anio:,.2f}")
            t2.metric("TOTAL ingreso (vida total)", f"S/ {total_total:,.2f}")

    st.write("")
    st.markdown(
        """
        <div class="card">
          <h3>📅 Calendario Colocaciones (Ene–Dic)</h3>
          <p>
            Dos modos:
            <b>(1) Evaluar Saldos</b>: ingresas saldos mensuales y la app estima ingresos y saldos requeridos en meses vacíos.
            <b>(2) Testear Desembolsos</b>: ingresas desembolsos por mes + plazo por desembolso; calcula ingreso que impacta en el año y permite acumular.
          </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.write("")

    modo_cal = st.radio(
        "Modo de calendario",
        ["Evaluar Saldos", "Testear Desembolsos"],
        horizontal=True,
        key="col_cal_modo"
    )

    meses = ["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]

    def parse_monto(txt: str):
        txt = (txt or "").strip()
        if txt == "":
            return None
        cleaned = txt.replace(" ", "").replace(",", "")
        try:
            v = float(cleaned)
            return v if v >= 0 else None
        except:
            return None

    # =========================
    # MODO 1: EVALUAR SALDOS
    # =========================
    if modo_cal == "Evaluar Saldos":
        st.subheader("🟦 Evaluar Saldos (spread → ingresos + saldos requeridos)")

        cA, cB, cC = st.columns(3)
        with cA:
            ingreso_obj_anual = st.number_input(
                "Ingreso objetivo anual (S/)",
                min_value=0.0, value=1_000_000.0, step=10_000.0, format="%.2f",
                key="col_sal_ing_obj"
            )
        with cB:
            saldo_obj_prom = st.number_input(
                "Saldo promedio objetivo anual (S/)",
                min_value=0.0, value=50_000_000.0, step=500_000.0, format="%.2f",
                key="col_sal_saldo_obj"
            )
        with cC:
            spread_cal_pct = st.number_input(
                "Spread promedio anual (%)",
                min_value=0.0, value=4.00, step=0.10, format="%.2f",
                key="col_sal_spread"
            )

        spread_cal = spread_cal_pct / 100.0
        if spread_cal <= 0:
            st.error("El spread debe ser > 0.")
        else:
            r_m = (1 + spread_cal) ** (1/12) - 1

            st.markdown("#### Saldos por mes (S/) — deja vacío si no tienes")
            valores = []
            cols = st.columns(3)
            for i, mmes in enumerate(meses):
                with cols[i % 3]:
                    txt = st.text_input(
                        f"{mmes}",
                        value=st.session_state.get(f"col_sal_{i}", ""),
                        key=f"col_sal_{i}",
                        placeholder="Ej: 50000000 (vacío permitido)"
                    )
                    valores.append(parse_monto(txt))

            llenos = [(i, v) for i, v in enumerate(valores) if v is not None]
            vacios = [i for i, v in enumerate(valores) if v is None]
            n_llenos = len(llenos)
            n_vacios = len(vacios)

            suma_saldos_llenos = sum(v for _, v in llenos)
            ingreso_acum = suma_saldos_llenos * r_m
            saldo_prom_actual = (suma_saldos_llenos / n_llenos) if n_llenos > 0 else 0.0

            # ---- Meta INGRESO: saldo sugerido en vacíos ----
            suma_saldos_req_total = (ingreso_obj_anual / r_m) if ingreso_obj_anual > 0 else 0.0
            suma_saldos_faltante = max(suma_saldos_req_total - suma_saldos_llenos, 0.0)
            saldo_sugerido_vacios = (suma_saldos_faltante / n_vacios) if n_vacios > 0 else 0.0
            ingreso_proyectado = (suma_saldos_llenos + saldo_sugerido_vacios * n_vacios) * r_m

            # ---- Meta SALDO PROMEDIO: saldo requerido en vacíos ----
            suma_saldos_req_por_saldo = max((12 * saldo_obj_prom) - suma_saldos_llenos, 0.0)
            saldo_req_vacios_por_saldo = (suma_saldos_req_por_saldo / n_vacios) if n_vacios > 0 else 0.0
            saldo_prom_proy_por_saldo = (suma_saldos_llenos + saldo_req_vacios_por_saldo * n_vacios) / 12

            st.divider()

            k1, k2, k3, k4 = st.columns(4)
            k1.metric("Tasa mensual (spread)", f"{r_m*100:.4f}%")
            k2.metric("Ingreso acumulado (meses llenos)", f"S/ {ingreso_acum:,.2f}")
            k3.metric("Saldo promedio actual (meses llenos)", f"S/ {saldo_prom_actual:,.2f}")
            k4.metric("Ingreso proyectado anual", f"S/ {ingreso_proyectado:,.2f}")

            st.write("")
            st.markdown("#### Sugerencias automáticas para meses vacíos")

            if n_vacios == 0:
                st.success("✅ No hay meses vacíos. Ya modelaste todo el año.")
            else:
                colS1, colS2 = st.columns(2)
                with colS1:
                    st.info(
                        f"🎯 **Para cumplir ingreso objetivo**\n\n"
                        f"Meses vacíos: **{n_vacios}**\n\n"
                        f"Saldo sugerido por mes vacío: **S/ {saldo_sugerido_vacios:,.2f}**"
                    )
                with colS2:
                    st.info(
                        f"🏁 **Para cerrar con saldo promedio objetivo**\n\n"
                        f"Meses vacíos: **{n_vacios}**\n\n"
                        f"Saldo requerido por mes vacío: **S/ {saldo_req_vacios_por_saldo:,.2f}**\n\n"
                        f"Promedio anual proyectado (con ese plan): **S/ {saldo_prom_proy_por_saldo:,.2f}**"
                    )

    # =========================
    # MODO 2: TESTEAR DESEMBOLSOS
    # =========================
    else:
        st.subheader("🟧 Testear Desembolsos (por mes + plazo → ingreso en el año)")

        # Estado acumulado
        if "col_cal_ops" not in st.session_state:
            st.session_state.col_cal_ops = []
        if "col_cal_count" not in st.session_state:
            st.session_state.col_cal_count = 0

        cA, cB, cC = st.columns(3)
        with cA:
            spread_des_pct = st.number_input(
                "Spread promedio anual (%)",
                min_value=0.0, value=4.00, step=0.10, format="%.2f",
                key="col_des_spread"
            )
        with cB:
            st.caption("Ingreso anual se calcula solo con meses que caen en el año (Ene–Dic).")
            st.write("")
        with cC:
            nombre_cliente = st.text_input(
                "Nombre empresa (opcional)",
                value="",
                placeholder="Ej: Gloria",
                key="col_des_nombre"
            )

        spread_des = spread_des_pct / 100.0
        if spread_des <= 0:
            st.error("El spread debe ser > 0.")
        else:
            r_m = (1 + spread_des) ** (1/12) - 1

            st.markdown("#### Desembolsos por mes (S/) y plazo (meses)")
            st.caption("Pon desembolso y el plazo que quieras por mes. Dejar en blanco = 0.")

            desembolsos = []
            plazos = []

            cols = st.columns(3)
            for i, mmes in enumerate(meses):
                with cols[i % 3]:
                    d_txt = st.text_input(
                        f"{mmes} — Desembolso (S/)",
                        value=st.session_state.get(f"col_des_{i}", ""),
                        key=f"col_des_{i}",
                        placeholder="Ej: 8000000"
                    )
                    p = st.number_input(
                        f"{mmes} — Plazo (meses)",
                        min_value=1, max_value=12, value=6, step=1,
                        key=f"col_des_plazo_{i}"
                    )

                    d = parse_monto(d_txt)
                    desembolsos.append(0.0 if d is None else d)
                    plazos.append(int(p))

            # Calcular ingreso que impacta este año (sumando cada mes)
            ingreso_anio_total = 0.0
            detalle = []

            for i in range(12):
                monto_des = desembolsos[i]
                if monto_des <= 0:
                    continue

                mes_num = i + 1
                plazo = plazos[i]

                ing_mensual = monto_des * r_m
                meses_disponibles = max(12 - mes_num + 1, 0)
                meses_impactan = min(plazo, meses_disponibles)
                ing_anio = ing_mensual * meses_impactan

                ingreso_anio_total += ing_anio

                detalle.append({
                    "Mes": meses[i],
                    "Desembolso (S/)": float(monto_des),
                    "Plazo (m)": int(plazo),
                    "Ingreso año (S/)": float(ing_anio),
                })

            st.divider()

            k1, k2, k3 = st.columns(3)
            k1.metric("Tasa mensual (spread)", f"{r_m*100:.4f}%")
            k2.metric("Ingreso total en el año (escenario)", f"S/ {ingreso_anio_total:,.2f}")
            k3.metric("N° desembolsos", f"{len(detalle)}")

            if len(detalle) > 0:
                with st.expander("Ver detalle por desembolso"):
                    st.table(detalle)

            st.write("")
            colB1, colB2 = st.columns(2)
            with colB1:
                if st.button("➕ ACUMULAR ingresos de este escenario", use_container_width=True):
                    st.session_state.col_cal_count += 1
                    tag = nombre_cliente.strip()
                    if tag == "":
                        tag = f"Escenario {st.session_state.col_cal_count}"

                    st.session_state.col_cal_ops.append({
                        "Nombre": tag,
                        "Ingreso año (S/)": float(ingreso_anio_total),
                        "Spread (%)": float(spread_des_pct),
                    })
                    st.success(f"Acumulado: {tag}")

            with colB2:
                if st.button("🧹 LIMPIAR acumulado escenarios", use_container_width=True):
                    st.session_state.col_cal_ops = []
                    st.session_state.col_cal_count = 0
                    st.warning("Acumulado de escenarios reiniciado.")

            st.write("")
            st.subheader("📋 Escenarios acumulados")

            if len(st.session_state.col_cal_ops) == 0:
                st.info("Aún no has acumulado escenarios.")
            else:
                st.table(st.session_state.col_cal_ops)
                total_acc = sum(x["Ingreso año (S/)"] for x in st.session_state.col_cal_ops)
                st.metric("TOTAL acumulado (ingreso año)", f"S/ {total_acc:,.2f}")




# ============ CASCARONES (por ahora) ============
def render_placeholder(nombre, descripcion):
    st.title(f"🧱 {nombre}")
    st.markdown(f"""
    <div class="card">
      <h3>Cascarón listo</h3>
      <p>{descripcion}</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    st.info("Aquí iremos metiendo inputs, supuestos, data (CSV/Excel) y visualizaciones tipo banca.")


# ============ ROUTER ============
if vista == "Inicio":
    render_inicio()
elif vista == "Depósitos":
    render_depositos()
elif vista == "Vista Cliente":
    render_placeholder("Vista Cliente", "KPIs por cliente, pricing, spread, saldos, evolución, y contribución a meta.")
elif vista == "Vista Cartera":
    render_placeholder("Vista Cartera", "Vista agregada por segmento, producto, moneda, plazo, sensibilidad y concentración.")
elif vista == "Colocaciones":
    render_colocaciones()
elif vista == "ROF":
    render_placeholder("ROF", "ROF: estructura de resultados financieros; drivers, margen, y descomposición.")
elif vista == "INOF":
    render_placeholder("INOF", "INOF: ingresos no financieros/operacionales; comisiones, fees, cross-sell y tracking.")
