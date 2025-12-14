from flask import Flask, render_template, jsonify
import pandas as pd
import json

app = Flask(__name__)

# Load circuits data
circuits_df = pd.read_csv('circuits.csv')

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/circuits')
def get_circuits():
    circuits = circuits_df.to_dict(orient='records')
    return jsonify(circuits)

@app.route('/api/country_stats')
def get_country_stats():
    country_counts = circuits_df['country'].value_counts().reset_index()
    country_counts.columns = ['country', 'circuit_count']
    return jsonify(country_counts.to_dict(orient='records'))

@app.route('/api/circuit_by_id/<int:circuit_id>')
def get_circuit_by_id(circuit_id):
    circuit = circuits_df[circuits_df['circuitId'] == circuit_id]
    if not circuit.empty:
        return jsonify(circuit.iloc[0].to_dict())
    return jsonify({})

@app.route('/api/altitude_stats')
def get_altitude_stats():
    highest = circuits_df.nlargest(5, 'alt')[['name', 'country', 'alt']]
    lowest = circuits_df.nsmallest(5, 'alt')[['name', 'country', 'alt']]
    
    return jsonify({
        'highest': highest.to_dict(orient='records'),
        'lowest': lowest.to_dict(orient='records')
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)