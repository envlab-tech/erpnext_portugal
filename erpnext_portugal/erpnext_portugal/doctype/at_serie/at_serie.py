from frappe.model.document import Document


class ATSerie(Document):
	@property
	def naming_serie(self):
		return f"{self.document_type} {self.series_code}"
