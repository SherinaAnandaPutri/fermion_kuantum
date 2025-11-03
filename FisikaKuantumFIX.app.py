import numpy as np
import plotly.graph_objects as go

# ============================================================
# 🧠 Fungsi Dasar Fisika Kuantum: Fermion dalam Sumur Tak Hingga 1D
# ============================================================

def phi(n, x, L):
    """Fungsi gelombang partikel tunggal dalam sumur 1D."""
    return np.sqrt(2 / L) * np.sin((n * np.pi * x) / L)

def psi_non_interacting(x1, x2, L):
    """Fungsi gelombang antisimetri dua fermion tanpa interaksi."""
    phi1x1 = phi(1, x1, L)
    phi2x2 = phi(2, x2, L)
    phi2x1 = phi(2, x1, L)
    phi1x2 = phi(1, x2, L)
    return (phi1x1 * phi2x2 - phi2x1 * phi1x2) / np.sqrt(2)

def gaussian_interaction(x1, x2, sigma):
    """Model interaksi gaya tolak (repulsif) antara dua fermion."""
    return np.exp(-((x1 - x2)**2) / (2 * sigma**2))

def psi_interacting(x1, x2, L, sigma):
    """Fungsi gelombang dua fermion dengan interaksi."""
    psi0 = psi_non_interacting(x1, x2, L)
    interaction = np.exp(-gaussian_interaction(x1, x2, sigma))
    return psi0 * interaction

# ============================================================
# ⚙️ Fungsi Utama untuk Membuat Visualisasi
# ============================================================

def generate_plots(L=1.0, N=100, sigma=0.1):
    x = np.linspace(0, L, N)
    X1, X2 = np.meshgrid(x, x)
    
    # Fungsi gelombang
    psi_non = psi_non_interacting(X1, X2, L)
    psi_int = psi_interacting(X1, X2, L, sigma)
    
    # Probabilitas |Ψ|²
    z_non = psi_non ** 2
    z_int = psi_int ** 2
    
    dx = x[1] - x[0]
    rho_non = np.sum(z_non, axis=1) * dx
    rho_int = np.sum(z_int, axis=1) * dx

    # =====================================================
    # 🌈 Definisi Skema Warna Mejikuhibiniu (Rainbow)
    # =====================================================
    mejikuhibiniu = [
        [0.0, "#ff0000"],  # merah
        [0.16, "#ff7f00"], # jingga
        [0.33, "#ffff00"], # kuning
        [0.5, "#00ff00"],  # hijau
        [0.66, "#0000ff"], # biru
        [0.83, "#4b0082"], # nila
        [1.0, "#8b00ff"]   # ungu
    ]

    # =====================================================
    # 🔷 3D Surface Comparison (Tanpa & Dengan Interaksi)
    # =====================================================
    fig3d = go.Figure()

    fig3d.add_trace(go.Surface(
        x=x, y=x, z=z_non,
        colorscale=mejikuhibiniu,
        opacity=0.8,
        name="Tanpa Interaksi"
    ))

    fig3d.add_trace(go.Surface(
        x=x, y=x, z=z_int,
        colorscale=mejikuhibiniu,
        opacity=0.6,
        name="Dengan Interaksi"
    ))

    fig3d.update_layout(
        title="🌈 |Ψ(x₁,x₂)|² Dua Fermion 1D (Dengan & Tanpa Interaksi)",
        scene=dict(
            xaxis_title="x₁",
            yaxis_title="x₂",
            zaxis_title="|Ψ|²",
            bgcolor="#0a0f1a"
        ),
        paper_bgcolor="#0a0f1a",
        font={"color": "#e2e8f0"}
    )
    fig3d.show()

    # =====================================================
    # 🔥 Heatmap Perbandingan
    # =====================================================
    fig_heat = go.Figure()
    fig_heat.add_trace(go.Heatmap(
        z=z_non, x=x, y=x,
        colorscale=mejikuhibiniu,
        colorbar={"title": "|Ψ|²"},
        name="Tanpa Interaksi"
    ))
    fig_heat.add_trace(go.Heatmap(
        z=z_int, x=x, y=x,
        colorscale=mejikuhibiniu,
        showscale=False,
        opacity=0.6,
        name="Dengan Interaksi"
    ))
    fig_heat.update_layout(
        title="Heatmap Perbandingan |Ψ(x₁,x₂)|² (Mejikuhibiniu)",
        xaxis_title="x₁",
        yaxis_title="x₂",
        paper_bgcolor="#0a0f1a",
        plot_bgcolor="#0a0f1a",
        font={"color": "#e2e8f0"}
    )
    fig_heat.show()

    # =====================================================
    # 📈 Densitas Marginal ρ(x)
    # =====================================================
    fig_rho = go.Figure()
    fig_rho.add_trace(go.Scatter(
        x=x, y=rho_non,
        mode="lines",
        name="Tanpa Interaksi",
        line={"color": "#3b82f6", "width": 3}
    ))
    fig_rho.add_trace(go.Scatter(
        x=x, y=rho_int,
        mode="lines",
        name="Dengan Interaksi",
        line={"color": "#f59e0b", "width": 3}
    ))
    fig_rho.update_layout(
        title="Densitas Marginal ρ(x): Efek Interaksi Dua Fermion",
        xaxis_title="x",
        yaxis_title="ρ(x)",
        paper_bgcolor="#0a0f1a",
        plot_bgcolor="#0a0f1a",
        font={"color": "#e2e8f0"}
    )
    fig_rho.show()

# ============================================================
# 🚀 Jalankan Program
# ============================================================
if __name__ == "__main__":
    generate_plots(L=1.0, N=100, sigma=0.1)
