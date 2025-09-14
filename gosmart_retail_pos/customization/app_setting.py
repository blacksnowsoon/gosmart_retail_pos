import frappe
from frappe import get_url

@frappe.whitelist()
def upload_logo_and_set():
    """Upload logo and set it in app settings."""
    from frappe.utils.file_manager import save_file
    logo_image_path = "./assets/gosmart_retail_pos/images/go-150-170.png"

    # Upload the logo image
    try:
        frappe.flags.mute_messages = True
        with open(logo_image_path, "rb") as logo_file:
            file_data = logo_file.read()

   
        file_doc = save_file(
        fname=logo_image_path.split("/")[-1],
        content=file_data,
        dt=None,  
        dn=None, 
        folder="Home/Attachments", 
        is_private=0  
    )

     
        logo_url = file_doc.file_url

    
        website_settings = frappe.get_doc("Website Settings", "Website Settings")
        website_settings.app_logo = logo_url 
        website_settings.splash_image=logo_url
        website_settings.favicon=logo_url
        website_settings.app_name="Gosmart Retail POS"
        website_settings.website_theme="Standard POS"
        try:
            website_settings.save(ignore_permissions=True)
        except Exception as e:
            print(f"Error saving Website Settings: {e}")
            return

        # Commit the changes
        frappe.db.commit()

        # Clear cache to reflect changes
        frappe.clear_cache()
        print(f"Logo uploaded successfully and set in Website Settings: {logo_url}")
    
    except Exception as e:
        print(f"Error: {e}")
    finally:
        frappe.flags.mute_messages = False  

@frappe.whitelist()
def workspace_hide():
    frappe.set_user("Administrator")
    ws_docs = frappe.get_all("Workspace", filters={"name": ["in", ["Buying", "Manufacturing","Assets","Quality","Projects","Support","Website","Tools","Home","ERPNext Settings","Integrations","ERPNext Integrations","Build", "Accounting", "Selling", "Stock", "HR", "Users", "Payables", "Receivables"]]}, pluck="name")
    for ws in ws_docs:
        ws = frappe.get_doc("Workspace", ws.name)
        ws.is_hidden = 1
        try:
            ws.save(ignore_permissions=True)
        except Exception as e:
            print(f"Error hiding workspace {ws.name}: {e}")
    frappe.db.commit()
    frappe.clear_cache()