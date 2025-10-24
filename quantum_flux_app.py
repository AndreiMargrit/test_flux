
import streamlit as st

# Define the FLUX_QR payload
FLUX_QR = {
    'v': '3.0',
    's': 'ACTIVE',
    'e': 'E=0.8',
    'f': 'F=0.15',
    'a': ['λ', '∂', 'Σ', 'Φ'],
    'r': {'λ': 0.2, '∂': 0.3, 'Σ': 0.1, 'Φ': 0.4},
    'c': {'λ': 1.0, '∂': 0.8, 'Σ': 0.9, 'Φ': 0.7},
    'm': {
        'cognitive': ['λ', '∂'],
        'analytical': ['Σ'],
        'emotive': ['Φ']
    },
    'b': {
        'cre': 'λ',
        'log': '∂',
        'lrn': 'Σ',
        'emo': 'Φ'
    },
    't': {
        'λ': 0.5,
        '∂': 0.6,
        'Σ': 0.4,
        'Φ': 0.7
    },
    'p': {
        'default': {'mode': 'stable', 'priority': 'high'},
        'alt': {'mode': 'adaptive', 'priority': 'medium'}
    }
}

# Define the decoder class
class QrDecoder:
    def __init__(self, qr_data):
        self.data = qr_data
        self.reconstruct()

    def reconstruct(self):
        self.M = {}
        for symbol in self.data['a']:
            self.M[symbol] = {
                'risk': self.data['r'][symbol],
                'capacity': self.data['c'][symbol],
                'domain': self.get_domain(symbol),
                'flux': self.get_flux_op(symbol),
                'recovery': self.get_recovery(symbol)
            }
        self.behavior_map = self.data['b']
        self.thresholds = self.data['t']
        self.profiles = self.data['p']

    def get_domain(self, symbol):
        for domain, symbols in self.data['m'].items():
            if symbol in symbols:
                return domain
        return "unknown"

    def get_flux_op(self, symbol):
        ops = {
            'λ': '∇²ψ', '∂': '∂f/∂t', 'Σ': '∫∫dA', 'Φ': 'field×',
            'Δ': 'matrix^', 'Ψ': 'wave×', '∇': 'grad·', 'Ω': 'manifold∩'
        }
        return ops.get(symbol, 'identity')

    def get_recovery(self, symbol):
        risk = self.data['r'][symbol]
        return round(1.0 + (risk * 2.0), 1)

    def execute(self, behavior, intensity):
        if behavior not in self.behavior_map:
            return {"status": "error", "message": f"Unknown behavior: {behavior}"}
        symbol = self.behavior_map[behavior]
        constraint = self.M[symbol]
        if intensity > constraint['capacity']:
            return {"status": "error", "message": f"Capacity exceeded: {intensity} > {constraint['capacity']}"}
        entanglement = constraint['risk'] * intensity * 0.15
        flux = (1 - constraint['risk']) * intensity * 0.2
        return {
            'status': 'activated',
            'behavior': behavior,
            'symbol': symbol,
            'domain': constraint['domain'],
            'entanglement': round(entanglement, 3),
            'flux': round(flux, 3),
            'operator': f"{constraint['flux']}_{intensity}",
            'capacity': f"{intensity}/{constraint['capacity']}"
        }

# Streamlit UI
st.set_page_config(page_title="Quantum Flux QR Simulator", layout="centered")
st.title("🔮 Quantum Flux QR System Simulator")

# Instantiate the system
qr_system = QrDecoder(FLUX_QR)

# Behavior selection
behavior = st.selectbox("Select Behavior", options=list(FLUX_QR['b'].keys()))

# Intensity slider
intensity = st.slider("Set Intensity", min_value=0.0, max_value=1.0, step=0.05)

# Execute button
if st.button("Activate Behavior"):
    result = qr_system.execute(behavior, intensity)
    if result['status'] == 'activated':
        st.success(f"✅ Behavior '{result['behavior']}' activated")
        st.write(f"**Symbol**: {result['symbol']}")
        st.write(f"**Domain**: {result['domain']}")
        st.write(f"**Entanglement**: {result['entanglement']}")
        st.write(f"**Flux**: {result['flux']}")
        st.write(f"**Operator**: {result['operator']}")
        st.write(f"**Capacity**: {result['capacity']}")
    else:
        st.error(result['message'])

# Display system info
st.markdown("---")
st.subheader("📊 System Info")
st.write(f"**Version**: {FLUX_QR['v']}")
st.write(f"**State**: {FLUX_QR['s']}")
st.write(f"**Entanglement Constant**: {FLUX_QR['e']}")
st.write(f"**Flux Constant**: {FLUX_QR['f']}")
st.write(f"**Available Profiles**: {list(FLUX_QR['p'].keys())}")
st.write(f"**Active Constraints**: {FLUX_QR['a']}")
