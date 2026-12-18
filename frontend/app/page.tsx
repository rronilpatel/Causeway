'use client';

import React, { useState, useEffect, useCallback } from 'react';
import { api, Client, Project } from './services/api';
import { Header } from './components/Header';
import { HomeScreen } from './components/HomeScreen';
import { WorkspaceScreen } from './components/WorkspaceScreen';
import { NewClientModal } from './components/NewClientModal';
import { NewProjectModal } from './components/NewProjectModal';
import { ConfirmModal, ConfirmModalState } from './components/ConfirmModal';
import { Footer, FooterStats } from './components/footer';

import { useToast } from './components/ToastContext';

export default function Home() {
  const { showError, showSuccess } = useToast();
  const [clients, setClients] = useState<Client[]>([]);
  const [selectedClient, setSelectedClient] = useState<Client | null>(null);
  const [projects, setProjects] = useState<Project[]>([]);
  const [activeProject, setActiveProject] = useState<Project | null>(null);
  const [footerStats, setFooterStats] = useState<FooterStats | null>(null);

  const [loadingClients, setLoadingClients] = useState(false);
  const [loadingProjects, setLoadingProjects] = useState(false);
  const [confirmModal, setConfirmModal] = useState<ConfirmModalState | null>(null);

  // Modals
  const [isClientModalOpen, setIsClientModalOpen] = useState(false);
  const [isProjectModalOpen, setIsProjectModalOpen] = useState(false);
  const [editingClient, setEditingClient] = useState<Client | null>(null);
  const [editingProject, setEditingProject] = useState<Project | null>(null);

  const handleStatsChange = useCallback((stats: FooterStats) => {
    setFooterStats(stats);
  }, []);

  // Load Clients on mount
  useEffect(() => {
    loadClients();
  }, []);

  // When selected client changes, load its projects
  useEffect(() => {
    if (selectedClient) {
      loadProjects(selectedClient.client_id);
    } else {
      setProjects([]);
    }
  }, [selectedClient]);

  const loadClients = async () => {
    setLoadingClients(true);
    try {
      const fetchedClients = await api.fetchClients();
      setClients(fetchedClients);
      // Pre-select first client if available
      if (fetchedClients.length > 0) {
        setSelectedClient(fetchedClients[0]);
      }
    } catch (err) {
      console.error('Failed to load clients:', err);
    } finally {
      setLoadingClients(false);
    }
  };

  const loadProjects = async (clientId: string) => {
    setLoadingProjects(true);
    try {
      const fetchedProjects = await api.fetchProjects(clientId);
      setProjects(fetchedProjects);
    } catch (err) {
      console.error('Failed to load projects:', err);
      setProjects([]);
    } finally {
      setLoadingProjects(false);
    }
  };

  const handleCreateClient = async (name: string, outputStyle: string) => {
    const newClient = await api.createClient(name, outputStyle);
    setClients((prev) => [...prev, newClient]);
    setSelectedClient(newClient);
  };

  const handleUpdateClient = async (name: string, outputStyle: string) => {
    if (!editingClient) throw new Error('No client selected for editing');
    const updated = await api.updateClient({
      ...editingClient,
      name,
      output_style_template: outputStyle,
    });

    setClients((prev) =>
      prev.map((client) =>
        client.client_id === updated.client_id ? updated : client
      )
    );

    if (selectedClient?.client_id === updated.client_id) {
      setSelectedClient(updated);
    }

    showSuccess('Client Updated', `Saved changes for ${updated.name}.`);
    setEditingClient(null);
  };

  const handleCreateProject = async (
    clientId: string,
    data: { name: string; title?: string; problem_statement?: string; project_brief?: string }
  ) => {
    const newProject = await api.createProject(clientId, data);
    if (selectedClient?.client_id === clientId) {
      setProjects((prev) => [...prev, newProject]);
    } else {
      const clientToSelect = clients.find((c) => c.client_id === clientId);
      if (clientToSelect) {
        setSelectedClient(clientToSelect);
      }
    }
  };

  const handleUpdateProject = async (
    clientId: string,
    data: { name: string; title?: string; problem_statement?: string; project_brief?: string }
  ) => {
    if (!editingProject) throw new Error('No project selected for editing');

    const updated = await api.updateProject(clientId, editingProject.project_id, {
      name: data.name,
      title: data.title ?? null,
      problem_statement: data.problem_statement ?? null,
      project_brief: data.project_brief ?? null,
    });

    setProjects((prev) =>
      prev.map((project) =>
        project.project_id === updated.project_id ? updated : project
      )
    );

    if (activeProject?.project_id === updated.project_id) {
      setActiveProject(updated);
    }

    showSuccess('Project Updated', `Saved changes for ${updated.name}.`);
    setEditingProject(null);
  };

  const handleDeleteClient = (clientId: string) => {
    const clientObj = clients.find((c) => c.client_id === clientId);
    const clientName = clientObj ? clientObj.name : 'this client';
    setConfirmModal({
      isOpen: true,
      title: `Delete Client: ${clientName}`,
      message: `Are you sure you want to delete client "${clientName}" and all associated project workspaces? This action cannot be undone.`,
      confirmText: 'Delete Client',
      variant: 'danger',
      onConfirm: async () => {
        try {
          await api.deleteClient(clientId);
          const updatedClients = clients.filter((c) => c.client_id !== clientId);
          setClients(updatedClients);
          if (selectedClient?.client_id === clientId) {
            setSelectedClient(updatedClients.length > 0 ? updatedClients[0] : null);
          }
          showSuccess('Client Deleted', 'The client profile and associated workspaces were removed.');
        } catch (err: any) {
          showError('Delete Client Failed', err);
        }
      },
    });
  };

  const handleDeleteProject = (project: Project) => {
    const projectName = project.name || 'this project';
    setConfirmModal({
      isOpen: true,
      title: `Delete Project: ${projectName}`,
      message: `Are you sure you want to delete project "${projectName}"? This action cannot be undone.`,
      confirmText: 'Delete Project',
      variant: 'danger',
      onConfirm: async () => {
        try {
          await api.deleteProject(project.client_id, project.project_id);
          const updatedProjects = projects.filter((p) => p.project_id !== project.project_id);
          setProjects(updatedProjects);

          if (activeProject?.project_id === project.project_id) {
            setActiveProject(null);
          }

          if (editingProject?.project_id === project.project_id) {
            setEditingProject(null);
            setIsProjectModalOpen(false);
          }

          showSuccess('Project Deleted', `The project "${projectName}" was removed.`);
        } catch (err: any) {
          showError('Delete Project Failed', err);
        }
      },
    });
  };

  return (
    <div className="h-screen flex flex-col overflow-hidden bg-[#090D16] text-white">
      {/* Causeway Top Navigation Title Bar */}
      <Header
        onOpenNewClientModal={() => setIsClientModalOpen(true)}
        onOpenNewProjectModal={() => {
          setEditingProject(null);
          setIsProjectModalOpen(true);
        }}
        activeClientName={selectedClient?.name}
        activeProjectName={activeProject?.name}
        onBackToHome={() => setActiveProject(null)}
        isWorkspaceActive={Boolean(activeProject)}
      />

      {/* Main View Switcher */}
      <main className="flex-1 min-h-0 overflow-auto flex flex-col">
        {activeProject && selectedClient ? (
          <WorkspaceScreen
            client={selectedClient}
            project={activeProject}
            onBackToHome={() => setActiveProject(null)}
            onUpdateProject={(updated) => {
              setActiveProject(updated);
              setProjects((prev) =>
                prev.map((p) => (p.project_id === updated.project_id ? updated : p))
              );
            }}
            onStatsChange={handleStatsChange}
          />
        ) : (
          <HomeScreen
            clients={clients}
            selectedClient={selectedClient}
            projects={projects}
            onSelectClient={(client) => setSelectedClient(client)}
            onSelectProject={(project) => setActiveProject(project)}
            onOpenNewClientModal={() => {
              setEditingClient(null);
              setIsClientModalOpen(true);
            }}
            onOpenEditClientModal={(client) => {
              setEditingClient(client);
              setIsClientModalOpen(true);
            }}
            onOpenNewProjectModal={() => {
              setEditingProject(null);
              setIsProjectModalOpen(true);
            }}
            onOpenEditProjectModal={(project) => {
              setEditingProject(project);
              setIsProjectModalOpen(true);
            }}
            onDeleteProject={handleDeleteProject}
            onDeleteClient={handleDeleteClient}
            loadingClients={loadingClients}
            loadingProjects={loadingProjects}
          />
        )}
      </main>

      <Footer project={activeProject} stats={footerStats} />

      {/* Modal Dialogs */}
      <NewClientModal
        isOpen={isClientModalOpen}
        mode={editingClient ? 'edit' : 'create'}
        initialName={editingClient?.name}
        initialOutputStyle={editingClient?.output_style_template}
        onClose={() => {
          setIsClientModalOpen(false);
          setEditingClient(null);
        }}
        onSubmit={editingClient ? handleUpdateClient : handleCreateClient}
      />

      <NewProjectModal
        isOpen={isProjectModalOpen}
        mode={editingProject ? 'edit' : 'create'}
        initialName={editingProject?.name}
        initialTitle={editingProject?.title ?? ''}
        initialProblemStatement={editingProject?.problem_statement ?? ''}
        initialProjectBrief={editingProject?.project_brief ?? ''}
        onClose={() => {
          setIsProjectModalOpen(false);
          setEditingProject(null);
        }}
        clients={clients}
        selectedClientId={editingProject?.client_id ?? selectedClient?.client_id}
        onSubmit={editingProject ? handleUpdateProject : handleCreateProject}
      />

      <ConfirmModal
        state={confirmModal}
        onClose={() => setConfirmModal(null)}
      />
    </div>
  );
}
