# report_generator.py
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend to avoid threading issues
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import os

def generate_csv(output_path, analysis_data):
    # Create a more organized CSV with better formatting
    df = pd.DataFrame({
        "Filename": analysis_data["metric_data"]["Filename"],
        "Temperature (°C)": [f"{t:.1f}" for t in analysis_data["metric_data"]["Temperature"]],
        "Mean": [f"{v:.6f}" for v in analysis_data["metric_data"]["Mean"]],
        "Std_Deviation": [f"{v:.6f}" for v in analysis_data["metric_data"]["Std Deviation"]],
        "RMS": [f"{v:.6f}" for v in analysis_data["metric_data"]["RMS"]],
        "Entropy": [f"{v:.6f}" for v in analysis_data["metric_data"]["Entropy"]],
        "Contrast": [f"{v:.6f}" for v in analysis_data["metric_data"]["Contrast"]],
        "Energy": [f"{v:.2f}" for v in analysis_data["metric_data"]["Energy"]]
    })
    
    # Add summary information at the top
    from datetime import datetime
    
    summary_lines = [
        f"Liquid Crystal Phase Analysis Report",
        f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
        f"Total Images Analyzed: {len(analysis_data['metric_data']['Temperature'])}",
        f"Temperature Range: {min(analysis_data['metric_data']['Temperature']):.1f}°C - {max(analysis_data['metric_data']['Temperature']):.1f}°C",
        f"Phase Transitions Detected: {len(analysis_data['transitions'])}",
        ""
    ]
    
    # Write summary to CSV
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        for line in summary_lines:
            f.write(line + '\n')
        
        # Write the data
        df.to_csv(f, index=False)
    
    # Add transition information at the end
    with open(output_path, 'a', newline='', encoding='utf-8') as f:
        f.write('\n')
        f.write('Detected Phase Transitions:\n')
        for label, temp in analysis_data['transitions'].items():
            f.write(f"{temp:.1f}°C → {label}\n")

def generate_pdf(output_path, analysis_data):
    temps = analysis_data["metric_data"]["Temperature"]
    transitions = analysis_data["transitions"]
    filenames = analysis_data["metric_data"]["Filename"]

    metrics = [
        ("Mean", analysis_data["metric_data"]["Mean"], "#1f77b4"),
        ("Std Deviation", analysis_data["metric_data"]["Std Deviation"], "#2ca02c"),
        ("RMS", analysis_data["metric_data"]["RMS"], "#ff7f0e"),
        ("Entropy", analysis_data["metric_data"]["Entropy"], "#d62728"),
        ("Contrast", analysis_data["metric_data"]["Contrast"], "#9467bd"),
        ("Energy", analysis_data["metric_data"]["Energy"], "#17becf"),
    ]

    with PdfPages(output_path) as pdf:
        # Title page
        fig, ax = plt.subplots(figsize=(11, 8.5))
        ax.axis('off')
        
        # Title
        ax.text(0.5, 0.9, "Liquid Crystal Phase Analysis Report", 
                fontsize=24, fontweight='bold', ha='center', va='center',
                transform=ax.transAxes, color='#2c3e50')
        
        # Subtitle
        ax.text(0.5, 0.8, "CNN-Based Deep Learning Analysis", 
                fontsize=16, ha='center', va='center',
                transform=ax.transAxes, color='#7f8c8d')
        
        # Analysis summary
        ax.text(0.1, 0.6, "Analysis Summary:", fontsize=14, fontweight='bold',
                transform=ax.transAxes, color='#2c3e50')
        
        y_pos = 0.55
        ax.text(0.15, y_pos, f"• Total Images Analyzed: {len(temps)}", 
                fontsize=12, transform=ax.transAxes, color='#34495e')
        y_pos -= 0.05
        ax.text(0.15, y_pos, f"• Temperature Range: {min(temps):.1f}°C - {max(temps):.1f}°C", 
                fontsize=12, transform=ax.transAxes, color='#34495e')
        y_pos -= 0.05
        ax.text(0.15, y_pos, f"• Phase Transitions Detected: {len(transitions)}", 
                fontsize=12, transform=ax.transAxes, color='#34495e')
        
        # Detected transitions
        ax.text(0.1, 0.4, "Detected Phase Transitions:", fontsize=14, fontweight='bold',
                transform=ax.transAxes, color='#2c3e50')
        
        y_pos = 0.35
        for i, (label, temp) in enumerate(transitions.items()):
            ax.text(0.15, y_pos, f"• {temp:.1f}°C → {label}", 
                    fontsize=12, transform=ax.transAxes, color='#27ae60')
            y_pos -= 0.05
        
        # Generated date
        from datetime import datetime
        ax.text(0.5, 0.1, f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", 
                fontsize=10, ha='center', va='center',
                transform=ax.transAxes, color='#95a5a6', style='italic')
        
        pdf.savefig(fig)
        plt.close()

        # Data table page
        fig, ax = plt.subplots(figsize=(11, 8.5))
        ax.axis('off')
        
        # Table title
        ax.text(0.5, 0.95, "Detailed Analysis Results", 
                fontsize=18, fontweight='bold', ha='center', va='center',
                transform=ax.transAxes, color='#2c3e50')
        
        # Create clean data table
        df = pd.DataFrame({
            "Temperature (°C)": [f"{t:.1f}" for t in temps],
            "Filename": [f.split('.')[0] for f in filenames],  # Remove file extension
            "Mean": [f"{v:.4f}" for v in analysis_data["metric_data"]["Mean"]],
            "Std Dev": [f"{v:.4f}" for v in analysis_data["metric_data"]["Std Deviation"]],
            "RMS": [f"{v:.4f}" for v in analysis_data["metric_data"]["RMS"]],
            "Entropy": [f"{v:.4f}" for v in analysis_data["metric_data"]["Entropy"]],
            "Contrast": [f"{v:.4f}" for v in analysis_data["metric_data"]["Contrast"]],
            "Energy": [f"{v:.2f}" for v in analysis_data["metric_data"]["Energy"]]
        })
        
        # Create table with better formatting
        table = ax.table(cellText=df.values,
                        colLabels=df.columns,
                        loc='center',
                        cellLoc='center',
                        bbox=[0.05, 0.1, 0.9, 0.8])
        
        # Style the table
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(1, 2)
        
        # Color header row
        for i in range(len(df.columns)):
            table[(0, i)].set_facecolor('#3498db')
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        # Color alternating rows
        for i in range(1, len(df) + 1):
            for j in range(len(df.columns)):
                if i % 2 == 0:
                    table[(i, j)].set_facecolor('#f8f9fa')
                else:
                    table[(i, j)].set_facecolor('#ffffff')
        
        pdf.savefig(fig)
        plt.close()

        # Individual metric plots
        for label, values, color in metrics:
            fig, ax = plt.subplots(figsize=(10, 6))
            
            # Plot data
            ax.plot(temps, values, marker='o', color=color, linewidth=2, markersize=6)
            
            # Add transition lines
            for phase, temp in transitions.items():
                ax.axvline(x=temp, color='#e74c3c', linestyle='--', linewidth=2, alpha=0.7)
                ax.text(temp + 0.1, max(values) * 0.9, f"{temp:.1f}°C", 
                       rotation=90, fontsize=10, color='#e74c3c', fontweight='bold')
            
            # Styling
            ax.set_title(f"{label} vs Temperature", fontsize=16, fontweight='bold', pad=20, color='#2c3e50')
            ax.set_xlabel("Temperature (°C)", fontsize=12, color='#34495e')
            ax.set_ylabel(label, fontsize=12, color='#34495e')
            ax.invert_xaxis()
            ax.grid(True, alpha=0.3)
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            
            # Add some padding
            ax.margins(x=0.1)
            
            pdf.savefig(fig)
            plt.close()

        # Summary page with all metrics
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        axes = axes.flatten()
        
        for i, (label, values, color) in enumerate(metrics):
            ax = axes[i]
            ax.plot(temps, values, marker='o', color=color, linewidth=2, markersize=4)
            
            # Add transition lines
            for phase, temp in transitions.items():
                ax.axvline(x=temp, color='#e74c3c', linestyle='--', linewidth=1, alpha=0.7)
            
            ax.set_title(label, fontsize=12, fontweight='bold')
            ax.set_xlabel("Temperature (°C)")
            ax.invert_xaxis()
            ax.grid(True, alpha=0.3)
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
        
        plt.tight_layout()
        pdf.savefig(fig)
        plt.close()
