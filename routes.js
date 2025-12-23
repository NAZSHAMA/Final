import React from 'react';
import ComponentCreator from '@docusaurus/ComponentCreator';

export default [
  {
    path: '/ai-humanoid-robotics-book/__docusaurus/debug',
    component: ComponentCreator('/ai-humanoid-robotics-book/__docusaurus/debug', 'a0b'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/__docusaurus/debug/config',
    component: ComponentCreator('/ai-humanoid-robotics-book/__docusaurus/debug/config', 'f0a'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/__docusaurus/debug/content',
    component: ComponentCreator('/ai-humanoid-robotics-book/__docusaurus/debug/content', '46a'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/__docusaurus/debug/globalData',
    component: ComponentCreator('/ai-humanoid-robotics-book/__docusaurus/debug/globalData', '13c'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/__docusaurus/debug/metadata',
    component: ComponentCreator('/ai-humanoid-robotics-book/__docusaurus/debug/metadata', '276'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/__docusaurus/debug/registry',
    component: ComponentCreator('/ai-humanoid-robotics-book/__docusaurus/debug/registry', '0c6'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/__docusaurus/debug/routes',
    component: ComponentCreator('/ai-humanoid-robotics-book/__docusaurus/debug/routes', '29e'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog', '28c'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/archive',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/archive', '931'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/authors',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/authors', 'a0f'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/authors/all-sebastien-lorber-articles',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/authors/all-sebastien-lorber-articles', '8c4'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/authors/yangshun',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/authors/yangshun', '498'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/first-blog-post',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/first-blog-post', '116'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/long-blog-post',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/long-blog-post', 'fe1'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/mdx-blog-post',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/mdx-blog-post', '5e8'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/tags',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/tags', 'eb3'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/tags/docusaurus',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/tags/docusaurus', '36d'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/tags/facebook',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/tags/facebook', '398'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/tags/hello',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/tags/hello', '736'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/tags/hola',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/tags/hola', 'f97'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/blog/welcome',
    component: ComponentCreator('/ai-humanoid-robotics-book/blog/welcome', '7e7'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/markdown-page',
    component: ComponentCreator('/ai-humanoid-robotics-book/markdown-page', '420'),
    exact: true
  },
  {
    path: '/ai-humanoid-robotics-book/docs',
    component: ComponentCreator('/ai-humanoid-robotics-book/docs', '6de'),
    routes: [
      {
        path: '/ai-humanoid-robotics-book/docs',
        component: ComponentCreator('/ai-humanoid-robotics-book/docs', '849'),
        routes: [
          {
            path: '/ai-humanoid-robotics-book/docs',
            component: ComponentCreator('/ai-humanoid-robotics-book/docs', 'aba'),
            routes: [
              {
                path: '/ai-humanoid-robotics-book/docs/embodied-intelligence/',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/embodied-intelligence/', '1ef'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/ai-humanoid-robotics-book/docs/ethics-safety/',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/ethics-safety/', '9be'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/ai-humanoid-robotics-book/docs/fundamentals/robotics-basics',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/fundamentals/robotics-basics', '4e4'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/ai-humanoid-robotics-book/docs/intro',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/intro', '3be'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/ai-humanoid-robotics-book/docs/perception-planning-control/',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/perception-planning-control/', '812'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/ai-humanoid-robotics-book/docs/simulation/',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/simulation/', '2ca'),
                exact: true,
                sidebar: "tutorialSidebar"
              },
              {
                path: '/ai-humanoid-robotics-book/docs/tutorial-basics/congratulations',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/tutorial-basics/congratulations', 'f7f'),
                exact: true
              },
              {
                path: '/ai-humanoid-robotics-book/docs/tutorial-basics/create-a-blog-post',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/tutorial-basics/create-a-blog-post', 'cc0'),
                exact: true
              },
              {
                path: '/ai-humanoid-robotics-book/docs/tutorial-basics/create-a-document',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/tutorial-basics/create-a-document', 'e83'),
                exact: true
              },
              {
                path: '/ai-humanoid-robotics-book/docs/tutorial-basics/create-a-page',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/tutorial-basics/create-a-page', 'cce'),
                exact: true
              },
              {
                path: '/ai-humanoid-robotics-book/docs/tutorial-basics/deploy-your-site',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/tutorial-basics/deploy-your-site', '760'),
                exact: true
              },
              {
                path: '/ai-humanoid-robotics-book/docs/tutorial-basics/markdown-features',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/tutorial-basics/markdown-features', 'f50'),
                exact: true
              },
              {
                path: '/ai-humanoid-robotics-book/docs/tutorial-extras/manage-docs-versions',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/tutorial-extras/manage-docs-versions', 'a01'),
                exact: true
              },
              {
                path: '/ai-humanoid-robotics-book/docs/tutorial-extras/translate-your-site',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/tutorial-extras/translate-your-site', '163'),
                exact: true
              },
              {
                path: '/ai-humanoid-robotics-book/docs/vla-systems/',
                component: ComponentCreator('/ai-humanoid-robotics-book/docs/vla-systems/', '0e3'),
                exact: true,
                sidebar: "tutorialSidebar"
              }
            ]
          }
        ]
      }
    ]
  },
  {
    path: '/ai-humanoid-robotics-book/',
    component: ComponentCreator('/ai-humanoid-robotics-book/', '262'),
    exact: true
  },
  {
    path: '*',
    component: ComponentCreator('*'),
  },
];
