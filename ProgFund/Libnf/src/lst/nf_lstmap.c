/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

t_list *nf_lstmap(t_list *lst, void *(*f)(void *), void (*del)(void *)) {
  t_list *new_list;
  t_list *node;
  void *content;

  new_list = NULL;
  while (lst) {
    content = (*f)(lst->content);
    node = nf_lstnew(content);
    if (!node) {
      if (del)
        del(content);
      nf_lstclear(&new_list, del);
      return (NULL);
    }
    nf_lstadd_back(&new_list, node);
    lst = lst->next;
  }
  return (new_list);
}
