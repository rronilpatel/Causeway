// Causeway API Service Client

export interface Client {
  client_id: string;
  name: string;
  output_style_template: string;
  created_at: string;
  updated_at: string;
}

export interface Project {
  project_id: string;
  client_id: string;
  name: string;
  title: string | null;
  problem_statement: string | null;
  project_brief: string | null;
  user_stories: string | null;
  gatekeeper_audit?: string | null;
  gatekeeper_passed?: boolean;
  status: string;
  phase: string;
  created_at: string;
  updated_at: string;
}

export interface ProjectDocument {
  document_id: string;
  filename: string;
  doc_type: string;
  total_chunks: number;
}

export interface ConversationMessage {
  id: number;
  project_id: string;
  role: 'ai';
  content: string;
  phase: string | null;
  answer: string | null;
  answered_at: string | null;
  created_at: string;
}

export interface CompleteResponse {
  response: string;
  model: string;
  ready_to_advance: boolean;
}

export interface UserStoryItem {
  id: string;
  project_id: string;
  story_number: string;
  title: string;
  user_role: string | null;
  feature_goal: string | null;
  business_value: string | null;
  acceptance_criteria: string | null;
  raw_content: string | null;
  status: string;
  sort_order: number;
  created_at: string;
  updated_at: string;
}

export interface StoriesResponse {
  user_stories: string | null;
  generated: boolean;
  items?: UserStoryItem[];
}

const DEFAULT_API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';
const DEFAULT_AUTH_HEADER = 'Basic ' + btoa('causeway:causeway_secret');

class ApiService {
  private user: string = 'Business Analyst'
  private baseUrl: string = DEFAULT_API_BASE;

  setUser(user: string) {
    this.user = user;
  }

  getUser(): string {
    return this.user;
  }

  setBaseUrl(url: string) {
    this.baseUrl = url.replace(/\/+$/, '');
  }

  getBaseUrl(): string {
    return this.baseUrl;
  }

  private getHeaders(extraHeaders: Record<string, string> = {}): Record<string, string> {
    return {
      'Authorization': DEFAULT_AUTH_HEADER,
      ...extraHeaders,
    };
  }

  private async handleResponseError(res: Response, defaultPrefix: string): Promise<never> {
    try {
      const data = await res.json();
      if (data) {
        if (typeof data.detail === 'string' && data.detail.trim()) {
          throw new Error(data.detail.trim());
        } else if (Array.isArray(data.detail)) {
          const msgs = data.detail
            .map((item: any) => (item.msg ? `${item.loc ? item.loc.join('.') + ': ' : ''}${item.msg}` : JSON.stringify(item)))
            .join('\n');
          throw new Error(msgs || `${defaultPrefix}: ${res.statusText}`);
        } else if (data.message) {
          throw new Error(data.message);
        }
      }
    } catch (e: any) {
      if (e.message && !e.message.startsWith('Unexpected token') && !e.message.startsWith('JSON.parse')) {
        throw e;
      }
    }
    throw new Error(`${defaultPrefix}: ${res.statusText}`);
  }

  async fetchClients(): Promise<Client[]> {
    const res = await fetch(`${this.baseUrl}/api/clients/`, {
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to fetch clients');
    return res.json();
  }

  async createClient(name: string, output_style_template: string = 'markdown'): Promise<Client> {
    const res = await fetch(`${this.baseUrl}/api/clients/`, {
      method: 'POST',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify({ name, output_style_template }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to create client');
    return res.json();
  }

  async updateClient(client: Client): Promise<Client> {
    const res = await fetch(`${this.baseUrl}/api/clients/${client.client_id}`, {
      method: 'PUT',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify(client),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to update client');
    return res.json();
  }

  async deleteClient(clientId: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}`, {
      method: 'DELETE',
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to delete client');
    return res.status === 204 ? null : res.json();
  }

  async fetchProjects(clientId: string): Promise<Project[]> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/`, {
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to fetch projects');
    return res.json();
  }

  async createProject(clientId: string, data: { name: string; title?: string; problem_statement?: string; project_brief?: string }): Promise<Project> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/`, {
      method: 'POST',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify(data),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to create project');
    return res.json();
  }

  async getProjectDetails(clientId: string, projectId: string): Promise<Project> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}`, {
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to fetch project details');
    return res.json();
  }

  async updateProject(clientId: string, projectId: string, data: Partial<Project>): Promise<Project> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}`, {
      method: 'PUT',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify(data),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to update project');
    return res.json();
  }

  async deleteProject(clientId: string, projectId: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}`, {
      method: 'DELETE',
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to delete project');
    return res.status === 204 ? null : res.json();
  }

  async fetchProjectDocuments(projectId: string): Promise<ProjectDocument[]> {
    const res = await fetch(`${this.baseUrl}/api/rag/documents/${projectId}`, {
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) return [];
    const data = await res.json();
    return data.documents || [];
  }

  async uploadDocument(projectId: string, file: File): Promise<any> {
    const formData = new FormData();
    formData.append('file', file);

    const res = await fetch(`${this.baseUrl}/api/rag/upload?project_id=${projectId}`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: formData,
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to upload document');
    return res.json();
  }

  async deleteDocument(projectId: string, documentId: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}/api/rag/documents/${projectId}/${documentId}`, {
      method: 'DELETE',
      headers: this.getHeaders(),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to delete document');
    return res.status === 204 ? null : res.json();
  }

  async fetchConversationHistory(projectId: string): Promise<ConversationMessage[]> {
    const res = await fetch(`${this.baseUrl}/api/projects/${projectId}/conversations/`, {
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) return [];
    return res.json();
  }

  async addConversationMessage(projectId: string, role: 'ai' | 'user', content: string, phase: string): Promise<ConversationMessage> {
    const res = await fetch(`${this.baseUrl}/api/projects/${projectId}/conversations/`, {
      method: 'POST',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify({ role, content, phase }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to save message');
    return res.json();
  }

  async deleteConversationMessage(projectId: string, messageId: number): Promise<void> {
    const res = await fetch(`${this.baseUrl}/api/projects/${projectId}/conversations/${messageId}`, {
      method: 'DELETE',
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to delete message');
  }

  async submitAnswer(projectId: string, messageId: number, content: string): Promise<ConversationMessage> {
    const res = await fetch(`${this.baseUrl}/api/projects/${projectId}/conversations/${messageId}/answer`, {
      method: 'PUT',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify({ content }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to submit answer');
    return res.json();
  }

  async updateConversationMessage(projectId: string, messageId: number, content: string): Promise<ConversationMessage> {
    const res = await fetch(`${this.baseUrl}/api/projects/${projectId}/conversations/${messageId}`, {
      method: 'PUT',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify({ content }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to update message');
    return res.json();
  }

  async generateQuestions(clientId: string, projectId: string, promptOverride?: string): Promise<CompleteResponse> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/generate-questions`, {
      method: 'POST',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify({ user_prompt: promptOverride || null }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to generate questions');
    return res.json();
  }

  async checkPhaseReadiness(clientId: string, projectId: string): Promise<CompleteResponse> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/phase-check`, {
      method: 'POST',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify({}),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to check phase readiness');
    return res.json();
  }

  async advancePhase(clientId: string, projectId: string): Promise<Project> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/advance`, {
      method: 'PUT',
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to advance phase');
    return res.json();
  }

  async runGatekeeper(clientId: string, projectId: string): Promise<CompleteResponse> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/gatekeeper`, {
      method: 'POST',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify({}),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to run gatekeeper audit');
    return res.json();
  }

  async getSavedGatekeeperAudit(clientId: string, projectId: string): Promise<{ gatekeeper_audit: string | null; gatekeeper_passed: boolean; generated: boolean }> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/gatekeeper`, {
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) return { gatekeeper_audit: null, gatekeeper_passed: false, generated: false };
    return res.json();
  }

  async deleteGatekeeperAudit(clientId: string, projectId: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/gatekeeper`, {
      method: 'DELETE',
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) throw new Error(`Failed to delete gatekeeper audit: ${res.statusText}`);
    return res.json();
  }

  async generateStories(clientId: string, projectId: string): Promise<CompleteResponse> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/stories`, {
      method: 'POST',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify({}),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to generate user stories');
    return res.json();
  }

  async getSavedStories(clientId: string, projectId: string): Promise<StoriesResponse> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/stories`, {
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) return { user_stories: null, generated: false, items: [] };
    return res.json();
  }

  async updateUserStory(clientId: string, projectId: string, storyId: string, payload: Partial<UserStoryItem>): Promise<UserStoryItem> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/stories/${storyId}`, {
      method: 'PUT',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify(payload),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to update user story');
    return res.json();
  }

  async deleteUserStory(clientId: string, projectId: string, storyId: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/stories/${storyId}`, {
      method: 'DELETE',
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) await this.handleResponseError(res, 'Failed to delete user story');
    return res.json();
  }

  async deleteStories(clientId: string, projectId: string): Promise<any> {
    const res = await fetch(`${this.baseUrl}/api/clients/${clientId}/projects/${projectId}/stories`, {
      method: 'DELETE',
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) throw new Error(`Failed to delete user stories: ${res.statusText}`);
    return res.json();
  }

  // ── Checklist API Methods ─────────────────────────────────
  async getProjectChecklist(projectId: string): Promise<any[]> {
    try {
      const res = await fetch(`${this.baseUrl}/api/projects/${projectId}/checklist/`, {
        headers: this.getHeaders({ 'accept': 'application/json' }),
      });
      if (!res.ok) return [];
      return res.json();
    } catch {
      return [];
    }
  }

  async updateChecklistItem(
    projectId: string,
    itemId: string,
    payload: { completed?: boolean; status?: string; notes?: string; verified_by?: string; source_doc?: string }
  ): Promise<any> {
    const res = await fetch(`${this.baseUrl}/api/projects/${projectId}/checklist/${itemId}`, {
      method: 'PATCH',
      headers: this.getHeaders({ 'Content-Type': 'application/json', 'accept': 'application/json' }),
      body: JSON.stringify(payload),
    });
    if (!res.ok) throw new Error(`Failed to update checklist item: ${res.statusText}`);
    return res.json();
  }

  async getChecklistSummary(projectId: string): Promise<{ total_count: number; completed_count: number; percentage: number; is_complete: boolean }> {
    const res = await fetch(`${this.baseUrl}/api/projects/${projectId}/checklist/summary`, {
      headers: this.getHeaders({ 'accept': 'application/json' }),
    });
    if (!res.ok) throw new Error(`Failed to fetch checklist summary: ${res.statusText}`);
    return res.json();
  }
}

export const api = new ApiService();
