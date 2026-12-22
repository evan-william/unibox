import streamlit as st
from converters.word_to_pdf import convert_word_to_pdf
from converters.pdf_to_word import convert_pdf_to_word
from converters.excel_csv import convert_excel_to_csv, convert_csv_to_excel
from converters.html_markdown_to_pdf import convert_markdown_to_pdf, convert_html_to_pdf, convert_url_to_pdf
from database import track_conversion, get_file_size


def render():
    conversions = {
        "Word to PDF": render_word_to_pdf,
        "PDF to Word": render_pdf_to_word,
        "Excel to CSV": render_excel_to_csv,
        "CSV to Excel": render_csv_to_excel,
        "Markdown to PDF": render_markdown_to_pdf,
        "HTML to PDF": render_html_to_pdf,
    }
    conversion = st.selectbox("Conversion", tuple(conversions))
    conversions[conversion]()


def render_word_to_pdf():
    """Word to PDF conversion interface"""
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class='tool-card'>
                <h3>Word to PDF Converter</h3>
                <p>
                    Convert Microsoft Word documents (.docx) to PDF format 
                    with precise formatting and layout preservation. Perfect for sharing 
                    professional documents that look exactly as intended.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='info-box'>
                <h4>Key Features</h4>
                <ul>
                    <li>Preserves formatting</li>
                    <li>Maintains layout</li>
                    <li>High quality output</li>
                    <li>Fast processing</li>
                    <li>Professional results</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Upload your Word document",
        type=["docx"],
        help="Drag and drop your .docx file here or click to browse",
        key="word_to_pdf"
    )
    
    if uploaded_file:
        st.text(f"Selected file: {uploaded_file.name}")
        
        col1, col2, col3 = st.columns([2, 3, 2])
        with col2:
            if st.button("Convert to PDF", use_container_width=True, key="convert_word"):
                # Get file size before conversion
                file_size = get_file_size(uploaded_file)
                
                with st.spinner("Converting your document..."):
                    pdf_bytes = convert_word_to_pdf(uploaded_file)
                    
                    if pdf_bytes:
                        # Track successful conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="DOCX",
                            to_format="PDF",
                            conversion_type="document",
                            success=True
                        )
                        
                        st.success("Conversion completed successfully!")
                        
                        output_filename = f"{uploaded_file.name.rsplit('.', 1)[0]}.pdf"
                        st.download_button(
                            label="Download PDF",
                            data=pdf_bytes,
                            file_name=output_filename,
                            mime="application/pdf",
                            use_container_width=True
                        )
                    else:
                        # Track failed conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="DOCX",
                            to_format="PDF",
                            conversion_type="document",
                            success=False
                        )

def render_pdf_to_word():
    """PDF to Word conversion interface"""
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class='tool-card'>
                <h3>PDF to Word Converter</h3>
                <p>
                    Convert PDF files to editable Microsoft Word documents 
                    while maintaining structure and formatting. Extract text, images, 
                    and tables with high accuracy for easy editing.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='info-box'>
                <h4>Key Features</h4>
                <ul>
                    <li>Editable output</li>
                    <li>Text extraction</li>
                    <li>Layout preserved</li>
                    <li>Table support</li>
                    <li>Image retention</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Upload your PDF file",
        type=["pdf"],
        help="Drag and drop your .pdf file here or click to browse",
        key="pdf_to_word"
    )
    
    if uploaded_file:
        st.text(f"Selected file: {uploaded_file.name}")
        
        col1, col2, col3 = st.columns([2, 3, 2])
        with col2:
            if st.button("Convert to Word", use_container_width=True, key="convert_pdf"):
                # Get file size before conversion
                file_size = get_file_size(uploaded_file)
                
                with st.spinner("Processing your PDF..."):
                    docx_bytes = convert_pdf_to_word(uploaded_file)
                    
                    if docx_bytes:
                        # Track successful conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="PDF",
                            to_format="DOCX",
                            conversion_type="document",
                            success=True
                        )
                        
                        st.success("Conversion completed successfully!")
                        
                        output_filename = f"{uploaded_file.name.rsplit('.', 1)[0]}.docx"
                        st.download_button(
                            label="Download Word Document",
                            data=docx_bytes,
                            file_name=output_filename,
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            use_container_width=True
                        )
                    else:
                        # Track failed conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="PDF",
                            to_format="DOCX",
                            conversion_type="document",
                            success=False
                        )

def render_excel_to_csv():
    """Excel to CSV conversion interface"""
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class='tool-card'>
                <h3>Excel to CSV Converter</h3>
                <p>
                    Convert Excel spreadsheets to CSV format for universal 
                    compatibility and easy data sharing. Perfect for importing 
                    data into databases or other applications.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='info-box'>
                <h4>Key Features</h4>
                <ul>
                    <li>Universal format</li>
                    <li>Data preserved</li>
                    <li>Lightweight output</li>
                    <li>Easy sharing</li>
                    <li>Database ready</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Upload your Excel file",
        type=["xlsx", "xls"],
        help="Drag and drop your Excel file here or click to browse",
        key="excel_to_csv"
    )
    
    if uploaded_file:
        st.text(f"Selected file: {uploaded_file.name}")
        
        col1, col2, col3 = st.columns([2, 3, 2])
        with col2:
            if st.button("Convert to CSV", use_container_width=True, key="convert_excel"):
                # Get file size before conversion
                file_size = get_file_size(uploaded_file)
                
                with st.spinner("Converting..."):
                    csv_bytes = convert_excel_to_csv(uploaded_file)
                    
                    if csv_bytes:
                        # Track successful conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="XLSX",
                            to_format="CSV",
                            conversion_type="document",
                            success=True
                        )
                        
                        st.success("Conversion completed successfully!")
                        
                        output_filename = f"{uploaded_file.name.rsplit('.', 1)[0]}.csv"
                        st.download_button(
                            label="Download CSV",
                            data=csv_bytes,
                            file_name=output_filename,
                            mime="text/csv",
                            use_container_width=True
                        )
                    else:
                        # Track failed conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="XLSX",
                            to_format="CSV",
                            conversion_type="document",
                            success=False
                        )

def render_csv_to_excel():
    """CSV to Excel conversion interface"""
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class='tool-card'>
                <h3>CSV to Excel Converter</h3>
                <p>
                    Convert CSV files to Excel format with proper formatting 
                    and improved readability. Add formulas, charts, and 
                    professional styling to your data.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='info-box'>
                <h4>Key Features</h4>
                <ul>
                    <li>Professional format</li>
                    <li>Easy to edit</li>
                    <li>Formula support</li>
                    <li>Clean layout</li>
                    <li>Chart ready</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Upload your CSV file",
        type=["csv"],
        help="Drag and drop your .csv file here or click to browse",
        key="csv_to_excel"
    )
    
    if uploaded_file:
        st.text(f"Selected file: {uploaded_file.name}")
        
        col1, col2, col3 = st.columns([2, 3, 2])
        with col2:
            if st.button("Convert to Excel", use_container_width=True, key="convert_csv"):
                # Get file size before conversion
                file_size = get_file_size(uploaded_file)
                
                with st.spinner("Converting..."):
                    excel_bytes = convert_csv_to_excel(uploaded_file)
                    
                    if excel_bytes:
                        # Track successful conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="CSV",
                            to_format="XLSX",
                            conversion_type="document",
                            success=True
                        )
                        
                        st.success("Conversion completed successfully!")
                        
                        output_filename = f"{uploaded_file.name.rsplit('.', 1)[0]}.xlsx"
                        st.download_button(
                            label="Download Excel",
                            data=excel_bytes,
                            file_name=output_filename,
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.document",
                            use_container_width=True
                        )
                    else:
                        # Track failed conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="CSV",
                            to_format="XLSX",
                            conversion_type="document",
                            success=False
                        )

def render_markdown_to_pdf():
    """Markdown to PDF conversion interface"""
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class='tool-card'>
                <h3>Markdown to PDF Converter</h3>
                <p>
                    Convert Markdown files to professionally formatted 
                    PDF documents with beautiful styling, syntax highlighting, 
                    and support for tables and code blocks.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='info-box'>
                <h4>Key Features</h4>
                <ul>
                    <li>Styled output</li>
                    <li>Code highlighting</li>
                    <li>Table support</li>
                    <li>Professional look</li>
                    <li>GitHub style</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Upload your Markdown file",
        type=["md", "markdown"],
        help="Drag and drop your .md file here or click to browse",
        key="md_to_pdf"
    )
    
    if uploaded_file:
        st.text(f"Selected file: {uploaded_file.name}")
        
        col1, col2, col3 = st.columns([2, 3, 2])
        with col2:
            if st.button("Convert to PDF", use_container_width=True, key="convert_md"):
                # Get file size before conversion
                file_size = get_file_size(uploaded_file)
                
                with st.spinner("Converting..."):
                    pdf_bytes = convert_markdown_to_pdf(uploaded_file)
                    
                    if pdf_bytes:
                        # Track successful conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="MD",
                            to_format="PDF",
                            conversion_type="document",
                            success=True
                        )
                        
                        st.success("Conversion completed successfully!")
                        
                        output_filename = f"{uploaded_file.name.rsplit('.', 1)[0]}.pdf"
                        st.download_button(
                            label="Download PDF",
                            data=pdf_bytes,
                            file_name=output_filename,
                            mime="application/pdf",
                            use_container_width=True
                        )
                    else:
                        # Track failed conversion
                        track_conversion(
                            filename=uploaded_file.name,
                            file_size=file_size,
                            from_format="MD",
                            to_format="PDF",
                            conversion_type="document",
                            success=False
                        )

def render_html_to_pdf():
    """HTML/URL to PDF conversion interface"""
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class='tool-card'>
                <h3>HTML to PDF Converter</h3>
                <p>
                    Convert HTML files or websites to PDF documents 
                    with full CSS support and layout preservation. Perfect for 
                    archiving web pages or creating offline documentation.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='info-box'>
                <h4>Key Features</h4>
                <ul>
                    <li>CSS preserved</li>
                    <li>Layout intact</li>
                    <li>Website support</li>
                    <li>High fidelity</li>
                    <li>JavaScript render</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Upload HTML File", "Website URL"])
    
    with tab1:
        uploaded_file = st.file_uploader(
            "Upload your HTML file",
            type=["html", "htm"],
            help="Drag and drop your .html file here or click to browse",
            key="html_file"
        )
        
        if uploaded_file:
            st.text(f"Selected file: {uploaded_file.name}")
            
            col1, col2, col3 = st.columns([2, 3, 2])
            with col2:
                if st.button("Convert to PDF", use_container_width=True, key="convert_html"):
                    # Get file size before conversion
                    file_size = get_file_size(uploaded_file)
                    
                    with st.spinner("Converting..."):
                        pdf_bytes = convert_html_to_pdf(uploaded_file)
                        
                        if pdf_bytes:
                            # Track successful conversion
                            track_conversion(
                                filename=uploaded_file.name,
                                file_size=file_size,
                                from_format="HTML",
                                to_format="PDF",
                                conversion_type="document",
                                success=True
                            )
                            
                            st.success("Conversion completed successfully!")
                            
                            output_filename = f"{uploaded_file.name.rsplit('.', 1)[0]}.pdf"
                            st.download_button(
                                label="Download PDF",
                                data=pdf_bytes,
                                file_name=output_filename,
                                mime="application/pdf",
                                use_container_width=True
                            )
                        else:
                            # Track failed conversion
                            track_conversion(
                                filename=uploaded_file.name,
                                file_size=file_size,
                                from_format="HTML",
                                to_format="PDF",
                                conversion_type="document",
                                success=False
                            )
    
    with tab2:
        url_input = st.text_input(
            "Website URL",
            placeholder="https://example.com",
            help="Enter the complete URL including https://",
            key="url_input"
        )
        
        if url_input:
            st.markdown(f"<div class='success-msg'>URL ready: {url_input}</div>", unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns([2, 3, 2])
            with col2:
                if st.button("Convert to PDF", use_container_width=True, key="convert_url"):
                    with st.spinner("Converting website to PDF..."):
                        pdf_bytes = convert_url_to_pdf(url_input)
                        
                        if pdf_bytes:
                            # Track successful conversion (estimate 500KB for URL)
                            track_conversion(
                                filename=url_input,
                                file_size=500000,  # Estimated size for URL
                                from_format="HTML",
                                to_format="PDF",
                                conversion_type="document",
                                success=True
                            )
                            
                            st.success("Conversion completed successfully!")
                            
                            from urllib.parse import urlparse
                            domain = urlparse(url_input).netloc or "website"
                            output_filename = f"{domain}.pdf"
                            
                            st.download_button(
                                label="Download PDF",
                                data=pdf_bytes,
                                file_name=output_filename,
                                mime="application/pdf",
                                use_container_width=True
                            )
                        else:
                            # Track failed conversion
                            track_conversion(
                                filename=url_input,
                                file_size=500000,
                                from_format="HTML",
                                to_format="PDF",
                                conversion_type="document",
                                success=False
                            )
