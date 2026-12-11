/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_lstclear(t_list **lst, void (*del)(void *)) {
  t_list *tmp;

  while (*lst) {
    tmp = (*lst)->next;
    nf_lstdelone(*lst, del);
    *lst = tmp;
  }
}
