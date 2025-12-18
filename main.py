import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QFileDialog, 
                             QTextEdit, QSpinBox, QComboBox, QGroupBox, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from converter import ASCIIArtConverter


class ASCIIArtGenerator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_image_path = None
        self.converter = ASCIIArtConverter()
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle('ASCII Art Generator')
        self.setGeometry(100, 100, 900, 700)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        file_group = QGroupBox("Image Selection")
        file_layout = QHBoxLayout()
        self.file_label = QLabel("No image selected")
        self.browse_btn = QPushButton("Browse Image")
        self.browse_btn.clicked.connect(self.browse_image)
        file_layout.addWidget(self.file_label)
        file_layout.addWidget(self.browse_btn)
        file_group.setLayout(file_layout)
        main_layout.addWidget(file_group)
        
        controls_group = QGroupBox("Settings")
        controls_layout = QVBoxLayout()
        
        width_layout = QHBoxLayout()
        width_layout.addWidget(QLabel("Width (characters):"))
        self.width_spin = QSpinBox()
        self.width_spin.setMinimum(20)
        self.width_spin.setMaximum(300)
        self.width_spin.setValue(100)
        width_layout.addWidget(self.width_spin)
        width_layout.addStretch()
        controls_layout.addLayout(width_layout)
        
        char_layout = QHBoxLayout()
        char_layout.addWidget(QLabel("Character Set:"))
        self.char_combo = QComboBox()
        self.char_combo.addItems(['standard', 'extended', 'blocks', 'simple', 'dense'])
        self.char_combo.currentTextChanged.connect(self.update_char_set)
        char_layout.addWidget(self.char_combo)
        char_layout.addStretch()
        controls_layout.addLayout(char_layout)
        
        self.generate_btn = QPushButton("Generate ASCII Art")
        self.generate_btn.clicked.connect(self.generate_ascii)
        self.generate_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        controls_layout.addWidget(self.generate_btn)
        
        controls_group.setLayout(controls_layout)
        main_layout.addWidget(controls_group)
        
        output_group = QGroupBox("ASCII Art Output")
        output_layout = QVBoxLayout()
        
        self.output_text = QTextEdit()
        self.output_text.setFont(QFont("Courier", 8))
        self.output_text.setReadOnly(True)
        output_layout.addWidget(self.output_text)
        
        save_layout = QHBoxLayout()
        save_layout.addStretch()
        self.save_btn = QPushButton("Save to File")
        self.save_btn.clicked.connect(self.save_ascii)
        self.save_btn.setEnabled(False)
        save_layout.addWidget(self.save_btn)
        output_layout.addLayout(save_layout)
        
        output_group.setLayout(output_layout)
        main_layout.addWidget(output_group)
        
        self.statusBar().showMessage("Ready - Select an image to begin")
    
    def browse_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Image",
            "",
            "Image Files (*.png *.jpg *.jpeg *.gif *.bmp *.webp)"
        )
        if file_path:
            self.current_image_path = file_path
            self.file_label.setText(file_path.split('/')[-1])
            self.statusBar().showMessage(f"Image loaded: {file_path}")
            self.generate_btn.setEnabled(True)
    
    def update_char_set(self, char_set):
        self.converter = ASCIIArtConverter(char_set)
        if self.current_image_path:
            self.generate_ascii()
    
    def generate_ascii(self):
        if not self.current_image_path:
            QMessageBox.warning(self, "No Image", "Please select an image first!")
            return
        
        try:
            width = self.width_spin.value()
            ascii_art = self.converter.image_to_ascii_simple(
                self.current_image_path,
                width=width
            )
            self.output_text.setPlainText(ascii_art)
            self.save_btn.setEnabled(True)
            self.statusBar().showMessage("ASCII art generated successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to generate ASCII art:\n{str(e)}")
            self.statusBar().showMessage(f"Error: {str(e)}")
    
    def save_ascii(self):
        if not self.output_text.toPlainText():
            QMessageBox.warning(self, "No Output", "Nothing to save!")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save ASCII Art",
            "ascii_art.txt",
            "Text Files (*.txt);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(self.output_text.toPlainText())
                QMessageBox.information(self, "Success", f"ASCII art saved to:\n{file_path}")
                self.statusBar().showMessage(f"Saved to: {file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save file:\n{str(e)}")


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    window = ASCIIArtGenerator()
    window.show()
    
    sys.exit(app.exec())


if __name__ == '__main__':
    main()

