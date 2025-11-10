
import {
    CartesianGrid,
    Line,
    LineChart,
    ReferenceLine,
    ResponsiveContainer,
    Tooltip,
    XAxis,
    YAxis,
} from "recharts";

function MetricGraph({ title, data, color = "#8884d8", transitionLines = [] }) {
  return (
    <div className="bg-white p-4 rounded-lg shadow border">
      <h3 className="text-lg font-semibold mb-3 text-gray-800">{title}</h3>
      <ResponsiveContainer width="100%" height={250}>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="temp" reversed />
          <YAxis />
          <Tooltip />
          <Line type="monotone" dataKey="value" stroke={color} strokeWidth={2} />
          {transitionLines.map((t, i) => (
            <ReferenceLine key={i} x={t} stroke="black" strokeDasharray="5 5" />
          ))}
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

export default MetricGraph;