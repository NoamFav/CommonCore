/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_lstdelone(t_list *lst, void (*del)(void *)) {
  if (!lst)
    return;
  if (del)
    (*del)(lst->content);
  free(lst);
}
