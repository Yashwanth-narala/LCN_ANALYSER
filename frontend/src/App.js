import { useState } from "react";
import FileUploader from "./components/FileUploader";
import MetricGraph from "./components/MetricGraph";
import ObservationPanel from "./components/ObservationPanel";

function App() {
  const [metrics, setMetrics] = useState(null);
  const [transitions, setTransitions] = useState({});
  const [csvUrl, setCsvUrl] = useState("");
  const [pdfUrl, setPdfUrl] = useState("");

  const handleAnalysisComplete = (data) => {
    setMetrics(data.metrics);
    setTransitions(data.transitions);
    setCsvUrl(data.csv_url);
    setPdfUrl(data.pdf_url);
  };

  const getGraphData = (label) => {
    return metrics["Temperature"].map((t, i) => ({
      temp: t,
      value: metrics[label][i],
    }));
  };

  return (
    <div className="max-w-6xl mx-auto p-6">
      <h1 className="text-3xl font-bold mb-6 text-center text-gray-800">🧪 Liquid Crystal CNN Analyzer</h1>
      <p className="text-center text-gray-600 mb-8">Analyze liquid crystal phase transitions using deep learning</p>

      <FileUploader onAnalysisComplete={handleAnalysisComplete} />

      {metrics && (
        <>
          <ObservationPanel metrics={metrics} transitions={transitions} />

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <MetricGraph title="Mean" data={getGraphData("Mean")} color="#3B82F6" transitionLines={Object.values(transitions)} />
            <MetricGraph title="Std Deviation" data={getGraphData("Std Deviation")} color="#10B981" transitionLines={Object.values(transitions)} />
            <MetricGraph title="RMS" data={getGraphData("RMS")} color="#F59E0B" transitionLines={Object.values(transitions)} />
            <MetricGraph title="Entropy" data={getGraphData("Entropy")} color="#EF4444" transitionLines={Object.values(transitions)} />
            <MetricGraph title="Contrast" data={getGraphData("Contrast")} color="#8B5CF6" transitionLines={Object.values(transitions)} />
            <MetricGraph title="Energy" data={getGraphData("Energy")} color="#14B8A6" transitionLines={Object.values(transitions)} />
          </div>

          <div className="mt-6 flex flex-col md:flex-row gap-4">
            <button 
              onClick={() => window.open(csvUrl, '_blank')} 
              className="bg-yellow-500 hover:bg-yellow-600 text-white px-4 py-2 rounded transition-colors"
            >
              ⬇️ Download CSV
            </button>
            <button 
              onClick={() => window.open(pdfUrl, '_blank')} 
              className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded transition-colors"
            >
              📄 Download PDF
            </button>
          </div>

          <div className="mt-6 bg-blue-50 p-4 rounded-lg border border-blue-200">
            <h2 className="text-lg font-semibold text-blue-800 mb-3">🧬 Detected Phase Transitions:</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {Object.entries(transitions).map(([label, temp], i) => (
                <div key={i} className="bg-white p-3 rounded border">
                  <div className="font-medium text-gray-700">{label}</div>
                  <div className="text-2xl font-bold text-blue-600">{temp}°C</div>
                </div>
              ))}
            </div>
          </div>
        </>
      )}
    </div>
  );
}

export default App;