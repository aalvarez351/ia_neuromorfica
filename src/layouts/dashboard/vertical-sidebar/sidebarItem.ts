// icons
import {
  QuestionOutlined,
  DashboardOutlined,
  ChromeOutlined,
  LoginOutlined,
  ProfileOutlined,
  ExperimentOutlined,
  BarChartOutlined,
  BookOutlined,
  HomeOutlined,
  VideoCameraOutlined
} from '@ant-design/icons-vue';

export interface menu {
  header?: string;
  title?: string;
  icon?: object;
  to?: string;
  divider?: boolean;
  chip?: string;
  chipColor?: string;
  chipVariant?: string;
  chipIcon?: string;
  children?: menu[];
  disabled?: boolean;
  type?: string;
  subCaption?: string;
}

const sidebarItem: menu[] = [
  { header: 'IA Neuromórfica' },
  {
    title: 'Dashboard',
    icon: DashboardOutlined,
    to: '/dashboard'
  },
  {
    title: 'Experimentos',
    icon: ExperimentOutlined,
    to: '/experiments'
  },
  {
    title: 'Resultados',
    icon: BarChartOutlined,
    to: '/results'
  },
  {
    title: 'Análisis Inmobiliario',
    icon: HomeOutlined,
    to: '/real-estate'
  },
  {
    title: 'Documentación',
    icon: BookOutlined,
    to: '/documentation'
  },
  {
    title: 'Visualización Neuromórfica',
    icon: ExperimentOutlined,
    to: '/neuromorphic-viz'
  },
  {
    title: 'Guía de Uso',
    icon: QuestionOutlined,
    to: '/user-guide'
  },
  {
    title: 'Video Explicativo',
    icon: VideoCameraOutlined,
    to: '/user-guide#video-intro',
    chip: 'Nuevo',
    chipColor: 'success',
    chipVariant: 'flat'
  },
  { header: 'Sistema' },
  {
    title: 'Código Fuente',
    icon: ChromeOutlined,
    to: '/code'
  }
];

export default sidebarItem;
