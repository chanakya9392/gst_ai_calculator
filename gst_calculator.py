def calculate_cgst_sgst(price, cgst, sgst):

    cgst_amt = price * cgst / 100
    sgst_amt = price * sgst / 100

    total_gst = cgst_amt + sgst_amt
    final_amount = price + total_gst

    return {
        "price": price,
        "cgst_amount": cgst_amt,
        "sgst_amount": sgst_amt,
        "total_gst": total_gst,
        "final_amount": final_amount
    }