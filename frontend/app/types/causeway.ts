export interface ChecklistItem {
  id: string;
  project_id?: string;
  category: string;
  title: string;
  description: string;
  completed: boolean;
  status: 'Completed' | 'In Progress' | 'Pending' | string;
  notes?: string;
  verified_by?: string;
  verifiedBy?: string;
  source_doc?: string;
  sourceDoc?: string;
  is_indented?: boolean;
  isIndented?: boolean;
  sort_order?: number;
}
