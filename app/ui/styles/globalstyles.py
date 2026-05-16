GLOBAL_STYLE = """

/* =====================================================
   GLOBAL
===================================================== */

QWidget {

    background-color: #0f1115;

    color: white;

    font-family: Segoe UI;

    font-size: 14px;
}

/* =====================================================
   SIDEBAR
===================================================== */

#sidebar {

    background-color: #151922;

    border-right: 1px solid #232833;
}

/* =====================================================
   LOGO
===================================================== */

#logo {

    font-size: 28px;

    font-weight: 800;

    color: white;

    padding: 20px 10px;
}

/* =====================================================
   MENU BUTTONS
===================================================== */

QPushButton {

    background-color: transparent;

    border: none;

    border-radius: 16px;

    padding: 16px 18px;

    text-align: left;

    font-size: 14px;

    font-weight: 600;

    color: #dbe4ee;
}

QPushButton:hover {

    background-color: #1f2633;
}

QPushButton:checked {

    background-color: #3b82f6;
}

/* =====================================================
   PRIMARY BUTTON
===================================================== */

#primary {

    background-color: #3b82f6;

    border-radius: 14px;

    font-weight: bold;
}

#primary:hover {

    background-color: #2563eb;
}

/* =====================================================
   TITLES
===================================================== */

#titulo {

    font-size: 42px;

    font-weight: 800;

    color: white;
}

#subtitulo {

    color: #94a3b8;

    font-size: 15px;
}

/* =====================================================
   CARDS
===================================================== */

#card {

    background-color: #171b24;

    border: 1px solid #232833;

    border-radius: 24px;

    padding: 28px;
}

#card:hover {

    border: 1px solid #3b82f6;
}

#card_titulo {

    color: #94a3b8;

    font-size: 13px;

    font-weight: 500;
}

#card_valor {

    font-size: 42px;

    font-weight: 700;

    color: white;
}

/* =====================================================
   INPUTS
===================================================== */

QLineEdit {

    background-color: #171b24;

    border: 1px solid #232833;

    border-radius: 16px;

    padding: 16px;

    color: white;

    font-size: 14px;
}

QLineEdit:focus {

    border: 1px solid #3b82f6;
}

/* =====================================================
   TABLES
===================================================== */

QTableWidget {

    background-color: #171b24;

    border: none;

    border-radius: 20px;

    padding: 14px;

    gridline-color: #232833;
}

QHeaderView::section {

    background-color: #1d2430;

    border: none;

    padding: 18px;

    font-weight: bold;

    color: white;
}

/* =====================================================
   LISTS
===================================================== */

QListWidget {

    background-color: #171b24;

    border: none;

    border-radius: 20px;

    padding: 14px;
}

QListWidget::item {

    background-color: #1d2430;

    margin-bottom: 12px;

    border-radius: 16px;

    padding: 20px;
}

QListWidget::item:hover {

    background-color: #252b38;
}

QListWidget::item:selected {

    background-color: #3b82f6;
}

/* =====================================================
   SCROLLBAR
===================================================== */

QScrollBar:vertical {

    border: none;

    background: #151922;

    width: 10px;

    margin: 0px;
}

QScrollBar::handle:vertical {

    background: #3b82f6;

    min-height: 30px;

    border-radius: 5px;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {

    height: 0px;
}

/* =====================================================
   COMBOBOX
===================================================== */

QComboBox {

    background-color: #171b24;

    border: 1px solid #232833;

    border-radius: 16px;

    padding: 14px;

    color: white;
}

QComboBox:hover {

    border: 1px solid #3b82f6;
}

/* =====================================================
   LABELS
===================================================== */

QLabel {

    background: transparent;
}

/* =====================================================
   FRAME
===================================================== */

QFrame {

    background: transparent;
}

"""