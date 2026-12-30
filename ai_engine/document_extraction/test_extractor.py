from document_extraction.extractor import extract_fields, identify_document_type

def test_extract_invoice_fields():
    text = """
    ABC Motors Repair Garage
    TAX INVOICE
    Invoice No: INV-2048
    Invoice Date: 20/11/2026
    Vehicle Number: TN09AB1234
    Grand Total: Rs. 25,000.00
    """
    fields, confidence = extract_fields(text)
    assert fields["invoice_number"] == "INV-2048"
    assert fields["vehicle_number"] == "TN09AB1234"
    assert fields["total_amount"] == 25000.0
    assert confidence["invoice_number"] > 0

def test_document_type():
    assert identify_document_type("Motor Insurance Policy Policy Number Policy Period") == "policy_document"
    assert identify_document_type("Claim Form Claimant Date of Loss") == "claim_form"
